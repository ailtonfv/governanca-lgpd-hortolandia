"""Balcão HTTP da PoC. As regras continuam nas funções de domínio."""

from pathlib import Path
from typing import Literal
from urllib.parse import urlencode
from datetime import datetime
from zoneinfo import ZoneInfo
import uuid

from fastapi import HTTPException, Depends, FastAPI, Form, Query, Request
from app.atos_interface import ato_registrado
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from app.apresentacoes_form1 import rotulo_apresentacao
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from app.extensao_medidas_form1 import (
    adotar_extensao_medidas, catalogo_efetivo, conteudo_da_estrutura, versao_estrutura,
    VERSAO_BASE, VERSAO_EXTENSAO, IDS_BLOCO_13_EXTENSAO,
)
from app.extensao_guarda_form1 import adotar_extensao_guarda, VERSAO_GUARDA
from app.rev18_form1 import adotar_rev18, VERSAO_REV18
from app.atribuicao_form1_integral import atribuir_arp_form1_integral
from app.ajudas_cartilha_form1 import SECOES_CARTILHA, VERSAO_CARTILHA_AJUDAS_FORM1
from app.cartilha_local import acesso_local_cartilha, secoes_cartilha_disponiveis
from app.conferencia_interna_form1_integral import (
    carregar_versao_para_conferencia,
    confirmar_conferencia_interna_form1_integral,
    devolver_conferencia_interna_form1_integral,
    solicitar_conferencia_interna_form1_integral,
)
from app.banco import motor
from app.consultas_interface import (carregar_central, carregar_conflitos_duplicidade_visiveis,
                                     carregar_opcoes_novo_registro, carregar_painel,
                                     carregar_registro, rotulo_interface, projetar_fluxo_conferencia)
from app.eventos import registrar_auditoria
from app.form1_sintetico import (CATEGORIAS_DADOS, CATEGORIAS_TITULARES,
                                 DESTINATARIOS_COMPARTILHAMENTO)
from app.form1_integral import (IDS_BLOCO_2, IDS_BLOCO_4, IDS_BLOCO_5, IDS_BLOCO_6, IDS_BLOCO_7, IDS_BLOCO_8, IDS_BLOCO_9, IDS_BLOCO_10, IDS_BLOCO_11, IDS_BLOCO_12, IDS_BLOCO_13, IDS_BLOCO_14,
                                IDS_PARTICIPANTE_BLOCO_3,
                                alternativas_outro_por_campo, campos_por_id)
from app.instrumentos import iniciar_preenchimento, salvar_rascunho
from app.modelos import ObjetoCatalogo, Pessoa
from app.rascunho_form1_integral import (adicionar_participante_form1_integral,
                                         adicionar_destinatario_10_2_1_form1_integral,
                                         atualizar_destinatario_10_2_1_form1_integral,
                                         iniciar_rascunho_form1_integral,
                                         remover_destinatario_10_2_1_form1_integral,
                                         remover_participante_form1_integral,
                                         salvar_bloco_1_form1_integral,
                                         salvar_bloco_2_form1_integral,
                                         salvar_bloco_4_form1_integral,
                                         salvar_bloco_5_form1_integral,
                                         salvar_bloco_6_form1_integral,
                                         salvar_bloco_7_form1_integral,
                                         salvar_bloco_8_form1_integral,
                                         salvar_bloco_9_form1_integral,
                                         salvar_bloco_10_form1_integral,
                                         salvar_bloco_11_form1_integral,
                                         salvar_bloco_12_form1_integral,
                                         salvar_bloco_13_form1_integral,
                                         salvar_bloco_14_form1_integral,
                                         salvar_cabecalho_bloco_3_form1_integral)
from app.workflow import criar_registro


PASTA_APP = Path(__file__).resolve().parent
app = FastAPI(title="PoC LGPD Hortolândia", docs_url=None, redoc_url=None)
app.mount("/estaticos", StaticFiles(directory=PASTA_APP / "estaticos"), name="estaticos")
from app.rotas_form2_preparacao import router as rotas_form2_preparacao
from app.form2_preparacao import projetar_navegacao_preparacao
from app.apresentacao_form2 import data_local, rotulo_demonstrativo
app.include_router(rotas_form2_preparacao)
from app.rotas_fila_form2 import router as rotas_fila_form2
from app.fila_form2 import PAPEIS, unidades
app.include_router(rotas_fila_form2)
from app.rotas_rev22_form1 import router as router_rev22_form1
app.include_router(router_rev22_form1)
from app.rotas_forms34 import router as router_forms34
app.include_router(router_forms34)
from app.dashboard.rotas import router as router_dashboard
app.include_router(router_dashboard)
paginas = Jinja2Templates(directory=PASTA_APP / "paginas")
from app.identidade_demonstrativa import configurar_identidade, dados_reais_demonstracao
configurar_identidade(paginas)
paginas.env.filters["rotulo_apresentacao"] = rotulo_apresentacao
paginas.env.globals["consulta_cartilha_local"] = acesso_local_cartilha
paginas.env.filters.update(data_local=data_local, rotulo_f2=rotulo_demonstrativo)
FUSO_OFICIAL = ZoneInfo("America/Sao_Paulo")
from app.erros_interface import instalar as instalar_erros_interface
instalar_erros_interface(app)


def _mensagem_salvamento(resultado, descricao):
    if resultado["permitido"]:
        if resultado.get("alterado") is False:
            return "Nenhuma alteração nova para salvar. O rascunho já estava atualizado."
        horario = datetime.now(FUSO_OFICIAL).strftime("%H:%M")
        return f"Rascunho salvo com sucesso às {horario}. {descricao}"
    return (
        "Não foi possível salvar. Suas alterações ainda não foram confirmadas. "
        + resultado["motivo"]
    )


def _normalizar_cascata_abertura(opcoes, valores):
    """Limpa escolhas dependentes que já não pertencem à cascata exibida."""

    valores = {**valores, "canais_ids": list(valores.get("canais_ids", []))}
    unidades_permitidas = {item["id"] for item in opcoes["unidades"]}
    objeto = next(
        (
            item for item in opcoes["objetos"]
            if item["id"] == valores["objeto_principal_id"]
            and item["tipo_objeto"] == valores["tipo_objeto"]
            and valores["unidade_id"] in item["unidades"]
        ),
        None,
    )
    objeto_invalidado = bool(valores["objeto_principal_id"] and objeto is None)
    if valores["unidade_id"] not in unidades_permitidas or objeto is None:
        valores.update({
            "objeto_principal_id": "",
            "contexto_id": "",
            "situacao_canais": "",
            "canais_ids": [],
        })
        return valores, objeto_invalidado, False

    if valores["situacao_canais"] != "identificados":
        valores["canais_ids"] = []
    contextos_permitidos = {
        item["id"] for item in opcoes["contextos"]
        if objeto is not None and objeto["id"] in item["objetos"]
    }
    contexto_invalidado = bool(
        valores["contexto_id"]
        and valores["contexto_id"] not in contextos_permitidos
    )
    if contexto_invalidado:
        valores["contexto_id"] = ""
    return valores, objeto_invalidado, contexto_invalidado


def obter_sessao():
    with Session(motor) as sessao:
        yield sessao


@app.get("/", response_class=HTMLResponse)
def inicio(
    request: Request,
    conta_id: str | None = Query(default=None, max_length=50),
    secretaria_id: str | None = Query(default=None, max_length=50),
):
    # Os favoritos e retornos anteriores usam /?conta_id= para abrir o painel.
    destino = "central" if conta_id is None else "painel_registros"
    parametros = {k: v for k, v in (("conta_id", conta_id), ("secretaria_id", secretaria_id)) if v is not None}
    return RedirectResponse(request.url_for(destino).include_query_params(**parametros), status_code=303)


def _erro_acesso_central(request, *, conta_indisponivel=False):
    titulo, mensagem, status = (
        ("Conta indisponível", ("A conta não existe ou está inativa." if dados_reais_demonstracao() else "A conta fictícia não existe ou está inativa."), 404)
        if conta_indisponivel else
        ("Secretaria indisponível", "Esta identidade não possui vínculo vigente para este contexto.", 403)
    )
    return paginas.TemplateResponse(request=request, name="erro.html",
                                   context={"titulo": titulo, "mensagem": mensagem}, status_code=status)


@app.get("/central", response_class=HTMLResponse)
def central(
    request: Request,
    conta_id: str = Query(default="CONTA-A1", max_length=50),
    secretaria_id: str | None = Query(default=None, max_length=50),
    entrar: bool = Query(default=False),
    sessao: Session = Depends(obter_sessao),
):
    acesso = carregar_central(sessao, conta_id)
    if acesso is None:
        return _erro_acesso_central(request, conta_indisponivel=True)
    if secretaria_id is not None and secretaria_id not in acesso["secretarias"]:
        return _erro_acesso_central(request)
    from app.apresentacao_entrada import apresentada, marcar
    if not entrar and not apresentada(request, conta_id):
        return RedirectResponse('/como-funciona?' + urlencode({'conta_id': conta_id}), status_code=303)
    from app.consultas_interface import usuarios_demonstracao, papeis_em_sessao
    from app.continuidade_apa import unidades_em_que_e_apa_atual
    pessoa_id = acesso["identidade"]["pessoa_id"]
    from app.central_instrumentos import cartoes_em_andamento, itens_em_andamento
    from app.caminho_central import caminho
    from app.aprendizados_publicos import consultar as aprendizados_publicos
    from app.cartilha_topicos import links_topicos
    from app.mapa_cartilha import CARTILHA_CENTRAL, CARTILHA_CENTRAL_DASHBOARD, CARTILHA_GLOSSARIO
    listas = itens_em_andamento(sessao, conta_id)
    from app.dashboard.fontes import escopo_da_conta
    try:
        escopo_da_conta(sessao, conta_id)
        exibir_dashboard = True
    except PermissionError:
        exibir_dashboard = False
    resposta = paginas.TemplateResponse(request=request, name="central.html", context={
        "exibir_dashboard": exibir_dashboard,
        "links_cartilha": links_topicos(request, conta_id, CARTILHA_CENTRAL, origem="central"),
        "links_cartilha_dashboard": links_topicos(request, conta_id, CARTILHA_CENTRAL_DASHBOARD, origem="dashboard")
            if exibir_dashboard else [],
        "links_cartilha_glossario": links_topicos(request, conta_id, CARTILHA_GLOSSARIO, origem="central"),
        "papel_sessao": papeis_em_sessao(sessao,conta_id),
        "pode_abrir_registro": bool(unidades_em_que_e_apa_atual(sessao,pessoa_id)),
        "cartoes_forms": cartoes_em_andamento(sessao, conta_id, listas),
        "caminho": caminho(sessao, conta_id, listas),
        "aprendizado": aprendizados_publicos(sessao, conta_id),
        "gabinete": bool(unidades(sessao, pessoa_id, 'demo34_gabinete')),
        **acesso, "conta_id": conta_id,
        "usuarios_demonstracao": usuarios_demonstracao(sessao, conta_id),
        "exibir_fila_form2": bool(unidades(sessao, pessoa_id, PAPEIS["principal"]) or unidades(sessao, pessoa_id, "gestor_fila")),
        "exibir_painel_dpo": bool(unidades(sessao, pessoa_id, PAPEIS["dpo"])),
        "outro_vinculo": any(v["papel"] != PAPEIS["dpo"] for v in acesso["identidade"]["designacoes"]),
        "selecao": secretaria_id or request.cookies.get(f"secretaria_{conta_id}"),
    })
    return marcar(resposta, conta_id)


@app.get("/como-funciona", response_class=HTMLResponse)
@app.get("/fluxograma", response_class=HTMLResponse)
def apoio_entrada(request: Request, conta_id: str = Query(default="CONTA-A1", max_length=50), sessao: Session = Depends(obter_sessao)):
    from app.cartilha_topicos import links_topicos
    from app.mapa_cartilha import CARTILHA_ABERTURA

    if carregar_central(sessao, conta_id) is None:
        return _erro_acesso_central(request, conta_indisponivel=True)
    pagina = "fluxograma" if request.url.path == "/fluxograma" else "como-funciona"
    resposta = paginas.TemplateResponse(request=request, name="apoio_" + pagina + ".html",
        context={"conta_id": conta_id,
                 "links_cartilha": links_topicos(request, conta_id, CARTILHA_ABERTURA[pagina], origem="central")})
    if pagina == 'como-funciona':
        from app.apresentacao_entrada import marcar
        marcar(resposta, conta_id)
    return resposta


@app.get("/central/providencias", response_class=HTMLResponse)
def providencias_central(request: Request, conta_id: str, etapa: str, sessao: Session = Depends(obter_sessao)):
    if carregar_central(sessao, conta_id) is None:
        return _erro_acesso_central(request, conta_indisponivel=True)
    from app.central_instrumentos import itens_em_andamento
    from app.caminho_central import ETAPAS, filtrar
    titulos = {e[0]: e[2] for e in ETAPAS}
    if etapa not in titulos:
        raise HTTPException(404, "Etapa inexistente.")
    listas = itens_em_andamento(sessao, conta_id)
    itens = filtrar([i for lista in listas.values() for i in lista], etapa)
    return paginas.TemplateResponse(request=request, name="central_itens.html", context={
        "conta_id": conta_id, "titulo_lista": titulos[etapa], "itens": itens})


@app.get("/central/itens/{form}", response_class=HTMLResponse)
def itens_central(request: Request, form: int, grupo: str | None = None, conta_id: str = Query(default="CONTA-A1", max_length=50), sessao: Session = Depends(obter_sessao)):
    if form not in (1, 2, 3, 4):
        raise HTTPException(404, "FORM inexistente.")
    if carregar_central(sessao, conta_id) is None:
        return _erro_acesso_central(request, conta_indisponivel=True)
    from app.central_instrumentos import itens_em_andamento
    return paginas.TemplateResponse(request=request, name="central_itens.html", context={
        "conta_id": conta_id, "form": form, "itens": [i for i in itens_em_andamento(sessao, conta_id)[form] if grupo is None or (grupo == "pendencias") == i["pendente"]]})


@app.get("/painel", response_class=HTMLResponse)
def painel_registros(
    request: Request,
    conta_id: str = Query(default="CONTA-A1", max_length=50),
    secretaria_id: str | None = Query(default=None, max_length=50),
    instrumento: Literal["form1", "form2"] | None = None,
    sessao: Session = Depends(obter_sessao),
):
    from app.cartilha_topicos import links_topicos
    from app.mapa_cartilha import CARTILHA_PAINEL

    acesso = carregar_central(sessao, conta_id)
    if acesso is None:
        return _erro_acesso_central(request, conta_indisponivel=True)
    if unidades(sessao, acesso["identidade"]["pessoa_id"], PAPEIS["dpo"]) and all(v["papel"] == PAPEIS["dpo"] for v in acesso["identidade"]["designacoes"]):
        return paginas.TemplateResponse(request=request, name="painel_agente_dpo.html", context={"conta_id":conta_id})
    secretarias = acesso["secretarias"]
    if secretaria_id is None:
        # Preferência de navegação por conta. O vínculo é verificado em todo acesso.
        anterior = request.cookies.get(f"secretaria_{conta_id}")
        if anterior in secretarias:
            secretaria_id = anterior
        elif len(secretarias) == 1:
            secretaria_id = next(iter(secretarias))
        else:
            return RedirectResponse(request.url_for("central").include_query_params(conta_id=conta_id), status_code=303)
    if secretaria_id not in secretarias:
        return _erro_acesso_central(request)
    from app.consultas_interface import papeis_em_sessao
    painel = carregar_painel(sessao, conta_id, secretaria_id=secretaria_id)
    if painel is None:
        return _erro_acesso_central(request)
    registros_exibidos = painel["registros"]
    if instrumento == "form2":
        registros_exibidos = []
        for registro in painel["registros"]:
            acesso_form2 = projetar_navegacao_preparacao(sessao, conta_id=conta_id, registro_id=registro["id"])
            if acesso_form2:
                registros_exibidos.append({**registro, "navegacao_form2": acesso_form2})
    for registro in painel["registros"]:
        for providencia in registro["providencias"]:
            if (
                providencia["categoria"] == "preenchimento_form1"
                and providencia.get("acao_tipo") == "iniciar"
            ):
                providencia["comando_id"] = str(uuid.uuid4())
    resposta = paginas.TemplateResponse(
        request=request,
        name="inicio.html",
        context={**painel, "papel_sessao":papeis_em_sessao(sessao,conta_id), "conta_id": conta_id, "secretaria": secretarias[secretaria_id],
                 "instrumento": instrumento, "registros_exibidos": registros_exibidos,
                 "pode_trocar_secretaria": len(secretarias) > 1,
                 "links_cartilha": links_topicos(request, conta_id, CARTILHA_PAINEL, origem="central")},
    )
    resposta.set_cookie(f"secretaria_{conta_id}", secretaria_id, httponly=True,
                        samesite="lax", secure=request.url.scheme == "https")
    return resposta


@app.get("/registros/novo", response_class=HTMLResponse)
def novo_registro(
    request: Request,
    conta_id: str = Query(default="CONTA-A1", max_length=50),
    mensagem: str | None = Query(default=None, max_length=500),
    erro: bool = Query(default=False),
    unidade_id: str = Query(default="", max_length=50),
    tipo_objeto: str = Query(default="", max_length=20),
    objeto_principal_id: str = Query(default="", max_length=50),
    contexto_id: str = Query(default="", max_length=20),
    situacao_canais: str = Query(default="", max_length=30),
    canais_ids: list[str] | None = Query(default=None),
    campos_erro: list[str] | None = Query(default=None),
    conflitos_codigos: list[str] | None = Query(default=None),
    sessao: Session = Depends(obter_sessao),
):
    opcoes = carregar_opcoes_novo_registro(sessao, conta_id)
    if opcoes is None:
        return paginas.TemplateResponse(
            request=request,
            name="erro.html",
            context={"titulo": "Conta indisponível", "mensagem": ("A identidade não existe ou está inativa." if dados_reais_demonstracao() else "A identidade fictícia não existe ou está inativa.")},
            status_code=404,
        )
    unidades_apa = {unidade["id"]: unidade["nome"] for unidade in opcoes["unidades"]}
    if unidade_id and unidade_id not in unidades_apa:
        return _erro_acesso_central(request)
    if not unidade_id:
        anterior = request.cookies.get(f"secretaria_{conta_id}")
        if anterior in unidades_apa:
            unidade_id = anterior
        elif len(unidades_apa) == 1:
            unidade_id = next(iter(unidades_apa))
    valores, objeto_invalidado, contexto_invalidado = _normalizar_cascata_abertura(
        opcoes,
        {
            "unidade_id": unidade_id,
            "tipo_objeto": tipo_objeto,
            "objeto_principal_id": objeto_principal_id,
            "contexto_id": contexto_id,
            "situacao_canais": situacao_canais,
            "canais_ids": canais_ids or [],
        },
    )
    conflitos = carregar_conflitos_duplicidade_visiveis(
        sessao, conta_id, conflitos_codigos or [],
    )
    return paginas.TemplateResponse(
        request=request,
        name="novo_registro.html",
        context={
            **opcoes,
            "conta_id": conta_id,
            "mensagem": mensagem,
            "erro": erro,
            "comando_g1": str(uuid.uuid4()),
            "nome_secretaria": unidades_apa.get(unidade_id),
            "valores": valores,
            "erros_campos": set(campos_erro or []),
            "objeto_invalidado": objeto_invalidado,
            "contexto_invalidado": contexto_invalidado,
            "conflitos_duplicidade": conflitos,
        },
    )


def _voltar_novo_registro(
    *, conta_id, mensagem, valores, campos_erro=(), conflitos_codigos=(), status_code=303,
):
    parametros = {
        "conta_id": conta_id,
        "mensagem": mensagem,
        "erro": "1",
        "unidade_id": valores.get("unidade_id", ""),
        "tipo_objeto": valores.get("tipo_objeto", ""),
        "objeto_principal_id": valores.get("objeto_principal_id", ""),
        "contexto_id": valores.get("contexto_id", ""),
        "situacao_canais": valores.get("situacao_canais", ""),
        "canais_ids": valores.get("canais_ids", []),
        "campos_erro": list(campos_erro),
        "conflitos_codigos": list(conflitos_codigos),
    }
    return RedirectResponse(
        url=f"/registros/novo?{urlencode(parametros, doseq=True)}",
        status_code=status_code,
    )


@app.post("/registros")
def criar_registro_pela_tela(
    conta_id: str = Form(max_length=50),
    comando_id: str = Form(max_length=64),
    tipo_objeto: str = Form(default="", max_length=20),
    objeto_principal_id: str = Form(default="", max_length=50),
    unidade_id: str = Form(default="", max_length=50),
    contexto_id: str = Form(default="", max_length=20),
    situacao_canais: str = Form(default="", max_length=30),
    canais_ids: list[str] | None = Form(default=None),
    justificativa: str = Form(default="", max_length=2000),
    sessao: Session = Depends(obter_sessao),
):
    valores = {
        "unidade_id": unidade_id,
        "tipo_objeto": tipo_objeto,
        "objeto_principal_id": objeto_principal_id,
        "contexto_id": contexto_id,
        "situacao_canais": situacao_canais,
        "canais_ids": canais_ids or [],
    }
    faltantes = []
    if not unidade_id:
        faltantes.append("unidade_id")
    if tipo_objeto not in {"servico", "processo", "atividade"}:
        faltantes.append("tipo_objeto")
    if not objeto_principal_id:
        faltantes.append("objeto_principal_id")
    if not situacao_canais:
        faltantes.append("situacao_canais")
    if not contexto_id:
        faltantes.append("contexto_id")
    if faltantes:
        return _voltar_novo_registro(
            conta_id=conta_id,
            mensagem="Revise os campos obrigatórios destacados antes de criar o Registro.",
            valores=valores,
            campos_erro=faltantes,
        )
    if situacao_canais not in {
        "identificados", "nenhum", "informacao_insuficiente"
    }:
        return _voltar_novo_registro(
            conta_id=conta_id,
            mensagem="A confirmação dos canais habituais é inválida.",
            valores=valores,
            campos_erro=["situacao_canais"],
        )
    objeto = sessao.get(ObjetoCatalogo, objeto_principal_id)
    if objeto is None or not objeto.ativo or tipo_objeto not in {"servico", "processo", "atividade"}:
        return _voltar_novo_registro(
            conta_id=conta_id,
            mensagem=("Objeto ou tipo fora do catálogo ativo. Se o item ainda não existe, "
                      "solicite revisão cadastral; não escolha outro item por aproximação."),
            valores=valores, campos_erro=["objeto_principal_id"],
        )
    if objeto.tipo_objeto != tipo_objeto:
        return _voltar_novo_registro(
            conta_id=conta_id,
            mensagem="O tipo escolhido não corresponde ao item do catálogo.",
            valores=valores,
            campos_erro=["tipo_objeto", "objeto_principal_id"],
        )
    resultado = criar_registro(
        sessao,
        comando_id=comando_id,
        conta_id=conta_id,
        unidade_id=unidade_id,
        contexto_id=contexto_id,
        titulo_objeto=objeto.nome_canonico,
        objeto_principal_id=objeto.id,
        canais_confirmados_ids=canais_ids or [],
        situacao_canais=situacao_canais,
        justificativa=justificativa, resolucao_familia="tratamento_autonomo" if justificativa.strip() else None,
    )
    sessao.commit()
    if resultado["permitido"]:
        parametros = {
            "conta_id": conta_id,
            "mensagem": ("Registro criado. Agora confirme quem será o responsável pelo "
                         "preenchimento do FORM 1."),
            "erro": "0",
        }
        return RedirectResponse(
            url=(f"/registros/{resultado['registro_id']}?{urlencode(parametros)}"
                 "#titulo-atribuicao-arp"),
            status_code=303,
        )
    motivo = resultado["motivo"]
    campo = "objeto_principal_id"
    if "contexto" in motivo:
        campo = "contexto_id"
    elif "canal" in motivo:
        campo = "situacao_canais"
    elif "Agente Público Autorizado" in motivo or "Secretaria" in motivo:
        campo = "unidade_id"
    conflitos_codigos = []
    if resultado.get("conflitos"):
        codigos_detectados = [
            item["registro_existente"] for item in resultado["conflitos"]
        ]
        conflitos_visiveis = carregar_conflitos_duplicidade_visiveis(
            sessao, conta_id, codigos_detectados,
        )
        conflitos_codigos = [item["codigo_lgpd"] for item in conflitos_visiveis]
        motivo = (
            f"Já existe o {conflitos_visiveis[0]['codigo_lgpd']} para este "
            f"{dict(servico='serviço',processo='processo',atividade='atividade').get(tipo_objeto,'item')} neste contexto."
            if conflitos_visiveis else
            "Já existe Registro LGPD para este item e contexto, mas seu perfil não "
            "possui acesso aos detalhes. Solicite orientação à governança responsável."
        )
    return _voltar_novo_registro(
        conta_id=conta_id, mensagem=motivo, valores=valores, campos_erro=[campo],
        conflitos_codigos=conflitos_codigos,
    )


CABECALHOS_CARTILHA = {
    "Cache-Control": "private, no-store", "X-Robots-Tag": "noindex, nofollow",
    "Referrer-Policy": "no-referrer", "X-Content-Type-Options": "nosniff",
    "Content-Security-Policy": "default-src 'none'; style-src 'self'; script-src 'self'; img-src 'self' data:; frame-ancestors 'none'; base-uri 'none'; form-action 'none'",
}


def _exigir_cartilha_local(request):
    if not acesso_local_cartilha(request):
        raise HTTPException(403, "Consulta da Cartilha restrita ao ambiente local da PoC.", headers=CABECALHOS_CARTILHA)


def _renderizar_cartilha(request, edicao, secao_id):
    from app.cartilha_local import EDICAO_INTEGRADA
    from app.ajudas_cartilha_form1 import titulo_topico
    from app.cartilha_topicos import catalogo_topicos, destinos_integrados

    if edicao == EDICAO_INTEGRADA:
        topicos = catalogo_topicos()
        conteudo = destinos_integrados(topicos).get(secao_id)
        titulo = topicos[secao_id]["nome"] if conteudo else None
    elif edicao == VERSAO_CARTILHA_AJUDAS_FORM1:
        conteudo = secoes_cartilha_disponiveis().get(secao_id)
        titulo = titulo_topico(secao_id) if conteudo else None
    else:
        conteudo = None
    if not conteudo:
        raise HTTPException(404, "Seção indisponível. Volte à aba do formulário ou do painel.", headers=CABECALHOS_CARTILHA)
    return paginas.TemplateResponse(
        request=request, name="cartilha_secao.html",
        context={"titulo_secao": titulo, "edicao": edicao, "pagina_isolada": True,
                 "conteudo_secao": conteudo}, headers=CABECALHOS_CARTILHA,
    )


@app.get("/registros/{registro_id}/cartilha/{edicao}/{secao_id}", response_class=HTMLResponse)
def consultar_cartilha_secao(
    registro_id: str, edicao: str, secao_id: str, request: Request,
    conta_id: str = Query(max_length=50), sessao: Session = Depends(obter_sessao),
    participacao_id: str | None = Query(default=None, max_length=50),
    objeto_id: str | None = Query(default=None, max_length=50),
):
    from app.cartilha_local import EDICAO_INTEGRADA
    from app.consultas_interface import pode_consultar_registro

    _exigir_cartilha_local(request)
    permitido = False
    try:
        if edicao == EDICAO_INTEGRADA and participacao_id and not objeto_id:
            from app.fila_form2 import autorizado, pessoa_ativa
            from app.modelos import ParticipacaoForm2

            pessoa = pessoa_ativa(sessao, conta_id)
            p = sessao.get(ParticipacaoForm2, participacao_id)
            permitido = bool(p and p.registro_id == registro_id and p.tipo == "principal"
                             and p.responsavel_id == pessoa.id and autorizado(sessao, pessoa, p))
        elif edicao == EDICAO_INTEGRADA and objeto_id and not participacao_id:
            from app.fluxo_forms34 import consultar

            objeto, *_ = consultar(sessao, conta_id, objeto_id)
            permitido = objeto.registro_id == registro_id
        elif not participacao_id and not objeto_id:
            permitido = pode_consultar_registro(sessao, conta_id, registro_id)
    except (PermissionError, ValueError):
        pass
    if not permitido:
        raise HTTPException(403, "Consulta não disponível para este Registro e agente.", headers=CABECALHOS_CARTILHA)
    return _renderizar_cartilha(request, edicao, secao_id)


@app.get("/ajuda/cartilha/{edicao}/{secao_id}", response_class=HTMLResponse)
def consultar_cartilha_apoio(
    request: Request, edicao: str, secao_id: str, origem: str = Query(max_length=30),
    conta_id: str = Query(max_length=50), sessao: Session = Depends(obter_sessao),
):
    from app.cartilha_local import EDICAO_INTEGRADA
    from app.fila_form2 import pessoa_ativa
    from app.dashboard.fontes import escopo_da_conta
    from app.mapa_cartilha import TOPICOS_APOIO

    _exigir_cartilha_local(request)
    if edicao != EDICAO_INTEGRADA or secao_id not in TOPICOS_APOIO.get(origem, ()):
        raise HTTPException(404, "Tópico indisponível nesta área.", headers=CABECALHOS_CARTILHA)
    try:
        if origem == "dashboard":
            escopo_da_conta(sessao, conta_id)
        else:
            pessoa_ativa(sessao, conta_id)
    except PermissionError as erro:
        raise HTTPException(403, str(erro), headers=CABECALHOS_CARTILHA) from erro
    return _renderizar_cartilha(request, edicao, secao_id)


@app.get("/registros/{registro_id}", response_class=HTMLResponse)
def detalhe_registro(
    registro_id: str,
    request: Request,
    conta_id: str = Query(default="CONTA-A1", max_length=50),
    mensagem: str | None = Query(default=None, max_length=300),
    erro: bool = Query(default=False),
    sessao: Session = Depends(obter_sessao),
):
    identidade, registro = carregar_registro(sessao, conta_id, registro_id)
    if identidade is None:
        return paginas.TemplateResponse(
            request=request,
            name="erro.html",
            context={"titulo": "Conta indisponível", "mensagem": ("A conta não existe ou está inativa." if dados_reais_demonstracao() else "A conta fictícia não existe ou está inativa.")},
            status_code=404,
        )
    if registro is None:
        return paginas.TemplateResponse(
            request=request,
            name="erro.html",
            context={"titulo": "Registro não encontrado", "mensagem": "O Registro informado não existe."},
            status_code=404,
        )
    if registro is False:
        registrar_auditoria(
            sessao,
            "tentativa_negada",
            "pessoa",
            identidade["pessoa_id"],
            {
                "acao_tentada": "consultar_registro",
                "objeto": registro_id,
                "conta_id": conta_id,
                "motivo": "Registro fora do alcance institucional da pessoa",
            },
        )
        sessao.commit()
        from app.consultas_interface import cartao_reduzido_registro
        return paginas.TemplateResponse(request=request,name='registro_reduzido.html',
            context=dict(conta_id=conta_id,cartao=cartao_reduzido_registro(sessao,conta_id,registro_id)))
    from sqlalchemy import select
    from app.cartilha_topicos import links_topicos
    from app.modelos import AvisoDpo, ParticipacaoForm2, Pessoa, Unidade
    participacao_principal = sessao.scalar(select(ParticipacaoForm2).where(
        ParticipacaoForm2.registro_id == registro_id, ParticipacaoForm2.tipo == "principal",
        ParticipacaoForm2.estado != "concluida",
    ).limit(1))
    return paginas.TemplateResponse(
        request=request,
        name="registro.html",
        context={
            "identidade": identidade,
            "registro": registro,
            "conta_id": conta_id,
            "mensagem": mensagem,
            "ato_registrado": ato_registrado(sessao, request.query_params.get("ato"), conta_id, registro_id=registro_id) if mensagem and not erro else None,
            "erro": erro,
            "links_pontos_atencao": {
                p["codigo"]: links_topicos(request, conta_id, p["chaves"], registro_id)
                for p in registro["pontos_atencao"]
            },
            "ingresso_na_fila": participacao_principal.entrada_em if participacao_principal else None,
            "dpo_comunicado": bool(participacao_principal and sessao.scalar(select(AvisoDpo.id).where(
                AvisoDpo.participacao_id == participacao_principal.id, AvisoDpo.tipo == "ciencia").limit(1))),
            "modo_legado": False,
            "esta_na_fila": participacao_principal,
            "fila_unidade": sessao.get(Unidade, participacao_principal.unidade_id).nome if participacao_principal else None,
            "fila_responsavel": sessao.get(Pessoa, participacao_principal.responsavel_id).nome
                if participacao_principal and participacao_principal.responsavel_id else None,
            "comando_encaminhar": str(uuid.uuid4()),
            "navegacao_form2": projetar_navegacao_preparacao(sessao, conta_id=conta_id, registro_id=registro_id),
            "comando_i1": str(uuid.uuid4()),
            "comando_i2": str(uuid.uuid4()),
            "comando_atribuir_arp": str(uuid.uuid4()),
            "comando_iniciar_integral": str(uuid.uuid4()),
            "comando_salvar_integral": str(uuid.uuid4()),
            "comando_solicitar_conferencia": str(uuid.uuid4()),
            "comando_salvar_bloco_2": str(uuid.uuid4()),
            "comando_salvar_bloco_3": str(uuid.uuid4()),
            "comando_adicionar_participante": str(uuid.uuid4()),
            "comando_salvar_bloco_4": str(uuid.uuid4()),
            "comando_salvar_bloco_5": str(uuid.uuid4()),
            "comando_salvar_bloco_6": str(uuid.uuid4()),
            "comando_salvar_bloco_7": str(uuid.uuid4()),
            "comando_salvar_bloco_8": str(uuid.uuid4()),
            "comando_salvar_bloco_9": str(uuid.uuid4()),
            "comando_salvar_bloco_10": str(uuid.uuid4()),
            "comando_adicionar_destinatario": str(uuid.uuid4()),
            "comandos_atualizar_destinatario": {
                item["id"]: str(uuid.uuid4()) for item in (
                    registro["form1_integral"]["rascunho"]["destinatarios_10_2_1"]
                    if registro["form1_integral"]["rascunho"] else []
                )
            },
            "comandos_remover_destinatario": {
                item["id"]: str(uuid.uuid4()) for item in (
                    registro["form1_integral"]["rascunho"]["destinatarios_10_2_1"]
                    if registro["form1_integral"]["rascunho"] else []
                )
            },
            "comando_salvar_bloco_11": str(uuid.uuid4()),
            "comando_salvar_bloco_12": str(uuid.uuid4()),
            "comando_salvar_bloco_13": str(uuid.uuid4()),
            "comando_adotar_medidas": str(uuid.uuid4()),
            "comando_adotar_guarda": str(uuid.uuid4()),
            "comando_adotar_rev18": str(uuid.uuid4()),
            "comando_salvar_bloco_14": str(uuid.uuid4()),
            "comandos_remover_participante": {
                participante["id"]: str(uuid.uuid4())
                for participante in (
                    registro["form1_integral"]["rascunho"]["participantes"]
                    if registro["form1_integral"]["rascunho"] else []
                )
            },
        },
    )


@app.get(
    "/registros/{registro_id}/questionario-sintetico-legado",
    response_class=HTMLResponse,
)
def questionario_sintetico_legado(
    registro_id: str,
    request: Request,
    conta_id: str = Query(default="CONTA-A1", max_length=50),
    mensagem: str | None = Query(default=None, max_length=300),
    erro: bool = Query(default=False),
    sessao: Session = Depends(obter_sessao),
):
    """Mantém o contrato 2 acessível fora da jornada operacional do Integral."""

    identidade, registro = carregar_registro(sessao, conta_id, registro_id)
    if identidade is None:
        return paginas.TemplateResponse(
            request=request,
            name="erro.html",
            context={"titulo": "Conta indisponível", "mensagem": ("A conta não existe ou está inativa." if dados_reais_demonstracao() else "A conta fictícia não existe ou está inativa.")},
            status_code=404,
        )
    if registro is None:
        return paginas.TemplateResponse(
            request=request,
            name="erro.html",
            context={"titulo": "Registro não encontrado", "mensagem": "O Registro informado não existe."},
            status_code=404,
        )
    if registro is False:
        registrar_auditoria(
            sessao,
            "tentativa_negada",
            "pessoa",
            identidade["pessoa_id"],
            {
                "acao_tentada": "consultar_questionario_sintetico_legado",
                "objeto": registro_id,
                "conta_id": conta_id,
                "motivo": "Registro fora do alcance institucional da pessoa",
            },
        )
        sessao.commit()
        return paginas.TemplateResponse(
            request=request,
            name="erro.html",
            context={
                "titulo": "Acesso negado",
                "mensagem": "Este Registro não pertence ao alcance institucional do agente simulado.",
            },
            status_code=403,
        )
    return paginas.TemplateResponse(
        request=request,
        name="registro.html",
        context={
            "identidade": identidade,
            "registro": registro,
            "conta_id": conta_id,
            "mensagem": mensagem,
            "erro": erro,
            "modo_legado": True,
            "comando_i1": str(uuid.uuid4()),
            "comando_i2": str(uuid.uuid4()),
        },
    )


def _voltar_ao_registro(registro_id, conta_id, resultado, sucesso, *, ancora=None, comando_id=None):
    mensagem = (
        sucesso
        if resultado["permitido"] or sucesso.startswith("Não foi possível salvar.")
        else resultado["motivo"]
    )
    parametros = {
        "conta_id": conta_id,
        "mensagem": mensagem,
        "erro": "0" if resultado["permitido"] else "1",
    }
    if comando_id and resultado["permitido"]:
        parametros["ato"] = comando_id
    fragmento = f"#{ancora}" if ancora else ""
    return RedirectResponse(
        url=f"/registros/{registro_id}?{urlencode(parametros)}{fragmento}",
        status_code=303,
    )


def _voltar_ao_questionario_legado(
    registro_id, conta_id, resultado, sucesso, *, ancora="titulo-form1",
):
    mensagem = sucesso if resultado["permitido"] else resultado["motivo"]
    parametros = {
        "conta_id": conta_id,
        "mensagem": mensagem,
        "erro": "0" if resultado["permitido"] else "1",
    }
    return RedirectResponse(
        url=(
            f"/registros/{registro_id}/questionario-sintetico-legado?"
            f"{urlencode(parametros)}#{ancora}"
        ),
        status_code=303,
    )


def _ancora_apos_salvar_bloco(
    numero_bloco: int, acao_pos_salvar: str | None, salvamento_permitido: bool,
) -> str:
    """Escolhe somente o destino visual; o comando de domínio continua único."""
    if not salvamento_permitido or acao_pos_salvar != "proximo":
        return f"titulo-bloco-{numero_bloco}"
    if numero_bloco < 14:
        return f"titulo-bloco-{numero_bloco + 1}"
    return "titulo-pre-validacao-form1"


@app.post("/registros/{registro_id}/form1-integral/atribuir-arp")
def atribuir_arp_integral(
    registro_id: str,
    conta_id: str = Form(max_length=50),
    comando_id: str = Form(max_length=64),
    modo: str = Form(max_length=20),
    arp_pessoa_id: str | None = Form(default=None, max_length=50),
    versao_lida: int = Form(ge=0),
    sessao: Session = Depends(obter_sessao),
):
    _, registro = carregar_registro(sessao, conta_id, registro_id)
    if not isinstance(registro, dict):
        return RedirectResponse(url=f"/?{urlencode({'conta_id': conta_id})}", status_code=303)
    resultado = atribuir_arp_form1_integral(
        sessao,
        comando_id=comando_id,
        conta_id=conta_id,
        registro_id=registro_id,
        modo=modo,
        arp_pessoa_id=arp_pessoa_id,
        versao_lida=versao_lida,
    )
    sessao.commit()
    arp = sessao.get(Pessoa, resultado.get("arp_pessoa_id")) if resultado["permitido"] else None
    if arp is None:
        sucesso = "Designação do ARP confirmada."
    elif resultado.get("reexecutado"):
        sucesso = f"A designação do ARP já foi processada. ARP atual: matrícula {arp.matricula} · {rotulo_interface(arp.nome)}."
    elif resultado.get("alterado"):
        sucesso = f"Designação do ARP confirmada. ARP atual: matrícula {arp.matricula} · {rotulo_interface(arp.nome)}."
    else:
        sucesso = f"Nenhuma alteração: matrícula {arp.matricula} · {rotulo_interface(arp.nome)} já é o ARP atual."
    return _voltar_ao_registro(
        registro_id, conta_id, resultado, sucesso, ancora="titulo-form1-integral",
        comando_id=comando_id,
    )


@app.post("/registros/{registro_id}/form1-integral/iniciar")
def iniciar_form1_integral(
    registro_id: str,
    conta_id: str = Form(max_length=50),
    comando_id: str = Form(max_length=64),
    sessao: Session = Depends(obter_sessao),
):
    _, registro = carregar_registro(sessao, conta_id, registro_id)
    if not isinstance(registro, dict):
        return RedirectResponse(url=f"/?{urlencode({'conta_id': conta_id})}", status_code=303)
    resultado = iniciar_rascunho_form1_integral(
        sessao,
        comando_id=comando_id,
        conta_id=conta_id,
        registro_id=registro_id,
    )
    sessao.commit()
    if resultado['permitido']:
        return RedirectResponse('/registros/'+registro_id+'/form1-rev22?'+urlencode({'conta_id':conta_id}), status_code=303)
    return _voltar_ao_registro(
        registro_id, conta_id, resultado, "Rascunho do FORM 1 iniciado.",
        ancora="titulo-proxima-providencia",
        comando_id=comando_id,
    )


@app.post("/registros/{registro_id}/form1-integral/bloco-1/salvar")
def salvar_bloco_1_integral(
    registro_id: str,
    conta_id: str = Form(max_length=50),
    comando_id: str = Form(max_length=64),
    versao_lida: int = Form(ge=1),
    referencia_existente: str = Form(default="", max_length=100),
    referencia_institucional: str = Form(default="", max_length=500),
    fluxo_recorrente: str = Form(default="", max_length=100),
    acao_pos_salvar: str = Form(default="permanecer", max_length=20),
    sessao: Session = Depends(obter_sessao),
):
    _, registro = carregar_registro(sessao, conta_id, registro_id)
    if not isinstance(registro, dict):
        return RedirectResponse(url=f"/?{urlencode({'conta_id': conta_id})}", status_code=303)
    respostas = {
        chave: valor.strip()
        for chave, valor in {
            "1.1": referencia_existente,
            "1.1.1": referencia_institucional,
            "1.4": fluxo_recorrente,
        }.items()
        if valor.strip()
    }
    resultado = salvar_bloco_1_form1_integral(
        sessao,
        comando_id=comando_id,
        conta_id=conta_id,
        registro_id=registro_id,
        versao_lida=versao_lida,
        respostas=respostas,
    )
    sessao.commit()
    return _voltar_ao_registro(
        registro_id, conta_id, resultado, _mensagem_salvamento(resultado, "Bloco 1 atualizado."),
        ancora=_ancora_apos_salvar_bloco(1, acao_pos_salvar, resultado["permitido"]),
        comando_id=comando_id,
    )


def _respostas_do_formulario(formulario, campo_ids, catalogo=None):
    catalogo = campos_por_id() if catalogo is None else catalogo
    respostas = {}
    for campo_id in campo_ids:
        nome = f"campo__{campo_id}"
        if catalogo[campo_id].controle in {
            "seleção múltipla (combo com marcações)",
            "reuso do catálogo de referência (ver campo indicado)",
        }:
            valores = [valor.strip() for valor in formulario.getlist(nome) if valor.strip()]
            if valores:
                respostas[campo_id] = valores
        else:
            valor = str(formulario.get(nome, "")).strip()
            if valor:
                respostas[campo_id] = valor
    return respostas


def _complementos_outro_do_formulario(formulario, campo_ids):
    elegiveis = set(alternativas_outro_por_campo()) & set(campo_ids)
    return {
        campo_id: str(formulario.get(f"complemento_outro__{campo_id}", ""))
        for campo_id in elegiveis
    }


@app.post("/registros/{registro_id}/form1-integral/bloco-2/salvar")
async def salvar_bloco_2_integral(
    registro_id: str, request: Request, sessao: Session = Depends(obter_sessao),
):
    formulario = await request.form()
    acao_pos_salvar = str(formulario.get("acao_pos_salvar", "permanecer"))
    conta_id = str(formulario.get("conta_id", ""))[:50]
    _, registro = carregar_registro(sessao, conta_id, registro_id)
    if not isinstance(registro, dict):
        return RedirectResponse(url=f"/?{urlencode({'conta_id': conta_id})}", status_code=303)
    resultado = salvar_bloco_2_form1_integral(
        sessao,
        comando_id=str(formulario.get("comando_id", ""))[:64],
        conta_id=conta_id,
        registro_id=registro_id,
        versao_lida=int(formulario.get("versao_lida", 0)),
        respostas=_respostas_do_formulario(formulario, IDS_BLOCO_2),
        complementos_outro=_complementos_outro_do_formulario(formulario, IDS_BLOCO_2),
    )
    sessao.commit()
    return _voltar_ao_registro(
        registro_id, conta_id, resultado, _mensagem_salvamento(resultado, "Bloco 2 atualizado."),
        ancora=_ancora_apos_salvar_bloco(2, acao_pos_salvar, resultado["permitido"]),
        comando_id=str(formulario.get("comando_id", ""))[:64],
    )


@app.post("/registros/{registro_id}/form1-integral/bloco-4/salvar")
async def salvar_bloco_4_integral(
    registro_id: str, request: Request, sessao: Session = Depends(obter_sessao),
):
    formulario = await request.form()
    acao_pos_salvar = str(formulario.get("acao_pos_salvar", "permanecer"))
    conta_id = str(formulario.get("conta_id", ""))[:50]
    resultado = salvar_bloco_4_form1_integral(
        sessao,
        comando_id=str(formulario.get("comando_id", ""))[:64],
        conta_id=conta_id,
        registro_id=registro_id,
        versao_lida=int(formulario.get("versao_lida", 0)),
        respostas=_respostas_do_formulario(formulario, IDS_BLOCO_4),
        complementos_outro=_complementos_outro_do_formulario(formulario, IDS_BLOCO_4),
    )
    sessao.commit()
    return _voltar_ao_registro(
        registro_id, conta_id, resultado, _mensagem_salvamento(resultado, "Bloco 4 atualizado."),
        ancora=_ancora_apos_salvar_bloco(4, acao_pos_salvar, resultado["permitido"]),
        comando_id=str(formulario.get("comando_id", ""))[:64],
    )


@app.post("/registros/{registro_id}/form1-integral/bloco-5/salvar")
async def salvar_bloco_5_integral(
    registro_id: str, request: Request, sessao: Session = Depends(obter_sessao),
):
    formulario = await request.form()
    acao_pos_salvar = str(formulario.get("acao_pos_salvar", "permanecer"))
    conta_id = str(formulario.get("conta_id", ""))[:50]
    resultado = salvar_bloco_5_form1_integral(
        sessao,
        comando_id=str(formulario.get("comando_id", ""))[:64],
        conta_id=conta_id,
        registro_id=registro_id,
        versao_lida=int(formulario.get("versao_lida", 0)),
        respostas=_respostas_do_formulario(formulario, IDS_BLOCO_5),
        complemento_outro=formulario.get("complemento_outro_5_1", ""),
    )
    sessao.commit()
    return _voltar_ao_registro(
        registro_id, conta_id, resultado, _mensagem_salvamento(resultado, "Bloco 5 atualizado."),
        ancora=_ancora_apos_salvar_bloco(5, acao_pos_salvar, resultado["permitido"]),
        comando_id=str(formulario.get("comando_id", ""))[:64],
    )


@app.post("/registros/{registro_id}/form1-integral/bloco-6/salvar")
async def salvar_bloco_6_integral(
    registro_id: str, request: Request, sessao: Session = Depends(obter_sessao),
):
    formulario = await request.form()
    acao_pos_salvar = str(formulario.get("acao_pos_salvar", "permanecer"))
    conta_id = str(formulario.get("conta_id", ""))[:50]
    resultado = salvar_bloco_6_form1_integral(
        sessao,
        comando_id=str(formulario.get("comando_id", ""))[:64],
        conta_id=conta_id,
        registro_id=registro_id,
        versao_lida=int(formulario.get("versao_lida", 0)),
        respostas=_respostas_do_formulario(formulario, IDS_BLOCO_6),
        complementos_outro=_complementos_outro_do_formulario(formulario, IDS_BLOCO_6),
    )
    sessao.commit()
    return _voltar_ao_registro(
        registro_id, conta_id, resultado, _mensagem_salvamento(resultado, "Bloco 6 atualizado."),
        ancora=_ancora_apos_salvar_bloco(6, acao_pos_salvar, resultado["permitido"]),
        comando_id=str(formulario.get("comando_id", ""))[:64],
    )


@app.post("/registros/{registro_id}/form1-integral/bloco-7/salvar")
async def salvar_bloco_7_integral(
    registro_id: str, request: Request, sessao: Session = Depends(obter_sessao),
):
    formulario = await request.form()
    acao_pos_salvar = str(formulario.get("acao_pos_salvar", "permanecer"))
    conta_id = str(formulario.get("conta_id", ""))[:50]
    resultado = salvar_bloco_7_form1_integral(
        sessao, comando_id=str(formulario.get("comando_id", ""))[:64],
        conta_id=conta_id, registro_id=registro_id,
        versao_lida=int(formulario.get("versao_lida", 0)),
        respostas=_respostas_do_formulario(formulario, IDS_BLOCO_7),
        complementos_outro=_complementos_outro_do_formulario(formulario, IDS_BLOCO_7),
    )
    sessao.commit()
    return _voltar_ao_registro(
        registro_id, conta_id, resultado, _mensagem_salvamento(resultado, "Bloco 7 atualizado."),
        ancora=_ancora_apos_salvar_bloco(7, acao_pos_salvar, resultado["permitido"]),
        comando_id=str(formulario.get("comando_id", ""))[:64],
    )


@app.post("/registros/{registro_id}/form1-integral/bloco-8/salvar")
async def salvar_bloco_8_integral(
    registro_id: str, request: Request, sessao: Session = Depends(obter_sessao),
):
    formulario = await request.form()
    acao_pos_salvar = str(formulario.get("acao_pos_salvar", "permanecer"))
    conta_id = str(formulario.get("conta_id", ""))[:50]
    resultado = salvar_bloco_8_form1_integral(
        sessao, comando_id=str(formulario.get("comando_id", ""))[:64],
        conta_id=conta_id, registro_id=registro_id,
        versao_lida=int(formulario.get("versao_lida", 0)),
        respostas=_respostas_do_formulario(formulario, IDS_BLOCO_8),
        complementos_outro=_complementos_outro_do_formulario(formulario, IDS_BLOCO_8),
    )
    sessao.commit()
    return _voltar_ao_registro(
        registro_id, conta_id, resultado, _mensagem_salvamento(resultado, "Bloco 8 atualizado."),
        ancora=_ancora_apos_salvar_bloco(8, acao_pos_salvar, resultado["permitido"]),
        comando_id=str(formulario.get("comando_id", ""))[:64],
    )


@app.post("/registros/{registro_id}/form1-integral/bloco-9/salvar")
async def salvar_bloco_9_integral(
    registro_id: str, request: Request, sessao: Session = Depends(obter_sessao),
):
    formulario = await request.form()
    acao_pos_salvar = str(formulario.get("acao_pos_salvar", "permanecer"))
    conta_id = str(formulario.get("conta_id", ""))[:50]
    resultado = salvar_bloco_9_form1_integral(
        sessao, comando_id=str(formulario.get("comando_id", ""))[:64],
        conta_id=conta_id, registro_id=registro_id,
        versao_lida=int(formulario.get("versao_lida", 0)),
        respostas=_respostas_do_formulario(formulario, IDS_BLOCO_9),
        complementos_outro=_complementos_outro_do_formulario(formulario, IDS_BLOCO_9),
    )
    sessao.commit()
    return _voltar_ao_registro(
        registro_id, conta_id, resultado, _mensagem_salvamento(resultado, "Bloco 9 atualizado."),
        ancora=_ancora_apos_salvar_bloco(9, acao_pos_salvar, resultado["permitido"]),
        comando_id=str(formulario.get("comando_id", ""))[:64],
    )


@app.post("/registros/{registro_id}/form1-integral/bloco-10/salvar")
async def salvar_bloco_10_integral(
    registro_id: str, request: Request, sessao: Session = Depends(obter_sessao),
):
    formulario = await request.form()
    acao_pos_salvar = str(formulario.get("acao_pos_salvar", "permanecer"))
    conta_id = str(formulario.get("conta_id", ""))[:50]
    resultado = salvar_bloco_10_form1_integral(
        sessao, comando_id=str(formulario.get("comando_id", ""))[:64],
        conta_id=conta_id, registro_id=registro_id,
        versao_lida=int(formulario.get("versao_lida", 0)),
        respostas=_respostas_do_formulario(formulario, IDS_BLOCO_10),
        complementos_outro=_complementos_outro_do_formulario(formulario, IDS_BLOCO_10),
    )
    sessao.commit()
    return _voltar_ao_registro(
        registro_id, conta_id, resultado, _mensagem_salvamento(resultado, "Bloco 10 atualizado."),
        ancora=_ancora_apos_salvar_bloco(10, acao_pos_salvar, resultado["permitido"]),
        comando_id=str(formulario.get("comando_id", ""))[:64],
    )


def _dados_destinatario_formulario(formulario):
    campos = (
        "categoria", "modalidade", "identificacao", "unidade_id", "cnpj",
        "instrumento", "classe_orgao_requisitante", "hipotese_requisicao",
        "meio_publicacao", "natureza_destinatario", "justificativa",
    )
    return {campo: str(formulario.get(f"destinatario__{campo}", ""))
            for campo in campos}


@app.post("/registros/{registro_id}/form1-integral/bloco-10/destinatarios/adicionar")
async def adicionar_destinatario_10_2_1_integral(
    registro_id: str, request: Request, sessao: Session = Depends(obter_sessao),
):
    formulario = await request.form()
    conta_id = str(formulario.get("conta_id", ""))[:50]
    resultado = adicionar_destinatario_10_2_1_form1_integral(
        sessao, comando_id=str(formulario.get("comando_id", ""))[:64],
        conta_id=conta_id, registro_id=registro_id,
        versao_lida=int(formulario.get("versao_lida", 0)),
        dados=_dados_destinatario_formulario(formulario),
    )
    sessao.commit()
    return _voltar_ao_registro(registro_id, conta_id, resultado,
                               "Destinatário incluído no rascunho com segurança.",
                               ancora="titulo-bloco-10", comando_id=str(formulario.get("comando_id", ""))[:64], )


@app.post("/registros/{registro_id}/form1-integral/bloco-10/destinatarios/{destinatario_id}/atualizar")
async def atualizar_destinatario_10_2_1_integral(
    registro_id: str, destinatario_id: str, request: Request,
    sessao: Session = Depends(obter_sessao),
):
    formulario = await request.form()
    conta_id = str(formulario.get("conta_id", ""))[:50]
    resultado = atualizar_destinatario_10_2_1_form1_integral(
        sessao, comando_id=str(formulario.get("comando_id", ""))[:64],
        conta_id=conta_id, registro_id=registro_id,
        versao_lida=int(formulario.get("versao_lida", 0)),
        destinatario_id=destinatario_id, dados=_dados_destinatario_formulario(formulario),
    )
    sessao.commit()
    return _voltar_ao_registro(registro_id, conta_id, resultado,
                               "Destinatário atualizado no rascunho com segurança.",
                               ancora="titulo-bloco-10", comando_id=str(formulario.get("comando_id", ""))[:64], )


@app.post("/registros/{registro_id}/form1-integral/bloco-10/destinatarios/{destinatario_id}/remover")
async def remover_destinatario_10_2_1_integral(
    registro_id: str, destinatario_id: str, request: Request,
    sessao: Session = Depends(obter_sessao),
):
    formulario = await request.form()
    conta_id = str(formulario.get("conta_id", ""))[:50]
    resultado = remover_destinatario_10_2_1_form1_integral(
        sessao, comando_id=str(formulario.get("comando_id", ""))[:64],
        conta_id=conta_id, registro_id=registro_id,
        versao_lida=int(formulario.get("versao_lida", 0)),
        destinatario_id=destinatario_id,
    )
    sessao.commit()
    return _voltar_ao_registro(registro_id, conta_id, resultado,
                               "Destinatário removido da visão ativa; histórico preservado.",
                               ancora="titulo-bloco-10", comando_id=str(formulario.get("comando_id", ""))[:64], )


@app.post("/registros/{registro_id}/form1-integral/bloco-11/salvar")
async def salvar_bloco_11_integral(
    registro_id: str, request: Request, sessao: Session = Depends(obter_sessao),
):
    formulario = await request.form()
    acao_pos_salvar = str(formulario.get("acao_pos_salvar", "permanecer"))
    conta_id = str(formulario.get("conta_id", ""))[:50]
    resultado = salvar_bloco_11_form1_integral(
        sessao, comando_id=str(formulario.get("comando_id", ""))[:64], conta_id=conta_id,
        registro_id=registro_id, versao_lida=int(formulario.get("versao_lida", 0)),
        respostas=_respostas_do_formulario(
            formulario, (*IDS_BLOCO_11, "11.2.5"), catalogo_efetivo(conteudo_da_estrutura(VERSAO_REV18)),
        ),
        estrutura_lida=formulario.get("estrutura_lida"),
        complementos_outro=_complementos_outro_do_formulario(formulario, IDS_BLOCO_11),
    )
    sessao.commit()
    return _voltar_ao_registro(
        registro_id, conta_id, resultado,
        _mensagem_salvamento(resultado, "Bloco 11 atualizado."),
        ancora=_ancora_apos_salvar_bloco(11, acao_pos_salvar, resultado["permitido"]),
        comando_id=str(formulario.get("comando_id", ""))[:64],
    )


@app.post("/registros/{registro_id}/form1-integral/adotar-rev18")
def adotar_revisao_18(
    registro_id: str, conta_id: str = Form(max_length=50),
    comando_id: str = Form(max_length=64), versao_lida: int = Form(ge=1),
    confirmar: str = Form(default=""), sessao: Session = Depends(obter_sessao),
):
    resultado = adotar_rev18(
        sessao, comando_id=comando_id, conta_id=conta_id, registro_id=registro_id,
        versao_lida=versao_lida, confirmar=confirmar == "sim",
    )
    sessao.commit()
    return _voltar_ao_registro(registro_id, conta_id, resultado, "REV18 adotada neste rascunho.",
                               ancora="titulo-bloco-11", comando_id=comando_id, )


@app.post("/registros/{registro_id}/form1-integral/bloco-12/adotar-extensao")
def adotar_guarda_bloco_12(
    registro_id: str, conta_id: str = Form(max_length=50),
    comando_id: str = Form(max_length=64), versao_lida: int = Form(ge=1),
    confirmar: str = Form(default=""), sessao: Session = Depends(obter_sessao),
):
    resultado = adotar_extensao_guarda(
        sessao, comando_id=comando_id, conta_id=conta_id, registro_id=registro_id,
        versao_lida=versao_lida, confirmar=confirmar == "sim",
    )
    sessao.commit()
    return _voltar_ao_registro(
        registro_id, conta_id, resultado,
        "Extensão de guarda adotada. Responda por operação; o conteúdo anterior foi preservado.",
        ancora="titulo-bloco-12",
        comando_id=comando_id,
    )


@app.post("/registros/{registro_id}/form1-integral/bloco-12/salvar")
async def salvar_bloco_12_integral(
    registro_id: str, request: Request, sessao: Session = Depends(obter_sessao),
):
    formulario = await request.form()
    acao_pos_salvar = str(formulario.get("acao_pos_salvar", "permanecer"))
    conta_id = str(formulario.get("conta_id", ""))[:50]
    try:
        estrutura = conteudo_da_estrutura(formulario.get("estrutura_lida") or VERSAO_BASE)
    except ValueError:
        estrutura = {}  # O domínio recusa a versão inválida sem gravar.
    catalogo = {**catalogo_efetivo({"extensao_guarda": {"versao": VERSAO_GUARDA}}),
                **catalogo_efetivo(estrutura)}
    ids_bloco = tuple(k for k in catalogo if k.startswith("12."))
    resultado = salvar_bloco_12_form1_integral(
        sessao, comando_id=str(formulario.get("comando_id", ""))[:64], conta_id=conta_id,
        registro_id=registro_id, versao_lida=int(formulario.get("versao_lida", 0)),
        respostas=_respostas_do_formulario(formulario, ids_bloco, catalogo),
        estrutura_lida=formulario.get("estrutura_lida"),
        complementos_outro=_complementos_outro_do_formulario(formulario, IDS_BLOCO_12),
    )
    sessao.commit()
    return _voltar_ao_registro(
        registro_id, conta_id, resultado,
        _mensagem_salvamento(resultado, "Bloco 12 atualizado."),
        ancora=_ancora_apos_salvar_bloco(12, acao_pos_salvar, resultado["permitido"]),
        comando_id=str(formulario.get("comando_id", ""))[:64],
    )


@app.post("/registros/{registro_id}/form1-integral/bloco-13/adotar-extensao")
def adotar_medidas_bloco_13(
    registro_id: str, conta_id: str = Form(max_length=50),
    comando_id: str = Form(max_length=64), versao_lida: int = Form(ge=1),
    confirmar: str = Form(default=""), sessao: Session = Depends(obter_sessao),
):
    resultado = adotar_extensao_medidas(
        sessao, comando_id=comando_id, conta_id=conta_id, registro_id=registro_id,
        versao_lida=versao_lida, confirmar=confirmar == "sim",
    )
    sessao.commit()
    return _voltar_ao_registro(
        registro_id, conta_id, resultado,
        "Extensão adotada. Responda separadamente 13.2 e 13.2.1; o histórico anterior foi preservado.",
        ancora="titulo-bloco-13",
        comando_id=comando_id,
    )


@app.post("/registros/{registro_id}/form1-integral/bloco-13/salvar")
async def salvar_bloco_13_integral(
    registro_id: str, request: Request, sessao: Session = Depends(obter_sessao),
):
    formulario = await request.form()
    acao_pos_salvar = str(formulario.get("acao_pos_salvar", "permanecer"))
    conta_id = str(formulario.get("conta_id", ""))[:50]
    resultado = salvar_bloco_13_form1_integral(
        sessao, comando_id=str(formulario.get("comando_id", ""))[:64], conta_id=conta_id,
        registro_id=registro_id, versao_lida=int(formulario.get("versao_lida", 0)),
        respostas=_respostas_do_formulario(
            formulario, IDS_BLOCO_13_EXTENSAO,
            catalogo_efetivo({"extensao_medidas": {"versao": VERSAO_EXTENSAO}}),
        ),
        estrutura_lida=formulario.get("estrutura_lida"),
        complementos_outro=_complementos_outro_do_formulario(formulario, IDS_BLOCO_13),
    )
    sessao.commit()
    return _voltar_ao_registro(
        registro_id, conta_id, resultado,
        _mensagem_salvamento(resultado, "Bloco 13 atualizado."),
        ancora=_ancora_apos_salvar_bloco(13, acao_pos_salvar, resultado["permitido"]),
        comando_id=str(formulario.get("comando_id", ""))[:64],
    )


@app.post("/registros/{registro_id}/form1-integral/bloco-14/salvar")
async def salvar_bloco_14_integral(
    registro_id: str, request: Request, sessao: Session = Depends(obter_sessao),
):
    formulario = await request.form()
    acao_pos_salvar = str(formulario.get("acao_pos_salvar", "permanecer"))
    conta_id = str(formulario.get("conta_id", ""))[:50]
    resultado = salvar_bloco_14_form1_integral(
        sessao, comando_id=str(formulario.get("comando_id", ""))[:64], conta_id=conta_id,
        registro_id=registro_id, versao_lida=int(formulario.get("versao_lida", 0)),
        respostas=_respostas_do_formulario(formulario, IDS_BLOCO_14),
        estrutura_lida=formulario.get("estrutura_lida"),
        complementos_outro=_complementos_outro_do_formulario(formulario, IDS_BLOCO_14),
    )
    sessao.commit()
    return _voltar_ao_registro(
        registro_id, conta_id, resultado,
        _mensagem_salvamento(resultado, "Bloco 14 atualizado."),
        ancora=_ancora_apos_salvar_bloco(14, acao_pos_salvar, resultado["permitido"]),
        comando_id=str(formulario.get("comando_id", ""))[:64],
    )


@app.post("/registros/{registro_id}/form1-integral/bloco-3/salvar")
def salvar_bloco_3_integral(
    registro_id: str,
    conta_id: str = Form(max_length=50),
    comando_id: str = Form(max_length=64),
    versao_lida: int = Form(ge=1),
    resposta_3_1: str = Form(default="", max_length=50),
    acao_pos_salvar: str = Form(default="permanecer", max_length=20),
    sessao: Session = Depends(obter_sessao),
):
    resultado = salvar_cabecalho_bloco_3_form1_integral(
        sessao, comando_id=comando_id, conta_id=conta_id,
        registro_id=registro_id, versao_lida=versao_lida,
        resposta_3_1=resposta_3_1.strip(),
    )
    sessao.commit()
    return _voltar_ao_registro(
        registro_id, conta_id, resultado, _mensagem_salvamento(resultado, "Bloco 3 atualizado."),
        ancora=_ancora_apos_salvar_bloco(3, acao_pos_salvar, resultado["permitido"]),
        comando_id=comando_id,
    )


@app.post("/registros/{registro_id}/form1-integral/participantes/adicionar")
async def adicionar_participante_integral(
    registro_id: str, request: Request, sessao: Session = Depends(obter_sessao),
):
    formulario = await request.form()
    conta_id = str(formulario.get("conta_id", ""))[:50]
    resultado = adicionar_participante_form1_integral(
        sessao,
        comando_id=str(formulario.get("comando_id", ""))[:64],
        conta_id=conta_id,
        registro_id=registro_id,
        versao_lida=int(formulario.get("versao_lida", 0)),
        respostas=_respostas_do_formulario(formulario, IDS_PARTICIPANTE_BLOCO_3),
        complementos_outro=_complementos_outro_do_formulario(
            formulario, IDS_PARTICIPANTE_BLOCO_3
        ),
    )
    sessao.commit()
    return _voltar_ao_registro(
        registro_id, conta_id, resultado, "Participante do Bloco 3 adicionado.",
        ancora="titulo-bloco-3",
        comando_id=str(formulario.get("comando_id", ""))[:64],
    )


@app.post("/registros/{registro_id}/form1-integral/participantes/{participante_id}/remover")
def remover_participante_integral(
    registro_id: str,
    participante_id: str,
    conta_id: str = Form(max_length=50),
    comando_id: str = Form(max_length=64),
    versao_lida: int = Form(ge=1),
    sessao: Session = Depends(obter_sessao),
):
    resultado = remover_participante_form1_integral(
        sessao, comando_id=comando_id, conta_id=conta_id,
        registro_id=registro_id, versao_lida=versao_lida,
        participante_id=participante_id,
    )
    sessao.commit()
    return _voltar_ao_registro(
        registro_id, conta_id, resultado, "Participante do Bloco 3 removido.",
        ancora="titulo-bloco-3",
        comando_id=comando_id,
    )


@app.post("/registros/{registro_id}/form1-integral/conferencia-interna/solicitar")
def solicitar_conferencia_interna(
    registro_id: str,
    conta_id: str = Form(max_length=50),
    comando_id: str = Form(max_length=64),
    versao_lida: int = Form(ge=1),
    sessao: Session = Depends(obter_sessao),
):
    resultado = solicitar_conferencia_interna_form1_integral(
        sessao, comando_id=comando_id, conta_id=conta_id,
        registro_id=registro_id, versao_lida=versao_lida,
    )
    sessao.commit()
    sucesso = (
        "Conferência interna solicitada ao APA. A versão "
        f"{resultado.get('versao_rascunho', versao_lida)} do rascunho foi "
        "preservada para consulta. Isso não submete nem conclui o FORM 1."
    )
    return _voltar_ao_registro(
        registro_id, conta_id, resultado, sucesso,
        ancora="titulo-conferencia-interna-form1",
        comando_id=comando_id,
    )


@app.get(
    "/registros/{registro_id}/form1-integral/conferencia-interna",
    response_class=HTMLResponse,
)
def consultar_conferencia_interna(
    registro_id: str,
    request: Request,
    conta_id: str = Query(default="CONTA-A1", max_length=50),
    sessao: Session = Depends(obter_sessao),
):
    resultado = carregar_versao_para_conferencia(
        sessao, conta_id=conta_id, registro_id=registro_id,
    )
    if resultado is None:
        sessao.commit()
        return paginas.TemplateResponse(
            request=request, name="erro.html",
            context={
                "titulo": "Conferência indisponível",
                "mensagem": "A versão não está disponível para este perfil.",
            },
            status_code=403,
        )
    registro, conferencia, snapshot, solicitante = resultado
    sessao.commit()
    respostas = snapshot.conteudo.get("form1_integral", {}).get("respostas", {})
    conteudo_snapshot = snapshot.conteudo.get("form1_integral", {})
    from app.cartilha_topicos import links_topicos
    from app.pontos_atencao_form1 import catalogo_nao_reconhecido, pontos_do_form1
    pontos = pontos_do_form1(conteudo_snapshot)
    catalogo = catalogo_efetivo(conteudo_snapshot)
    from app.rev22_form1 import respostas_conjuntos, blocos_com_respostas
    from sqlalchemy import select
    from app.modelos import ParticipacaoForm2
    participacao = sessao.scalar(select(ParticipacaoForm2).where(
        ParticipacaoForm2.registro_id == registro.id,
        ParticipacaoForm2.tipo == "principal",
        ParticipacaoForm2.estado != "concluida",
    ).limit(1))
    conjuntos_rev22 = respostas_conjuntos(conteudo_snapshot) if "revisao_22" in conteudo_snapshot else []
    return paginas.TemplateResponse(
        request=request,
        name="conferencia_form1_integral.html",
        context={
            "fluxo": projetar_fluxo_conferencia(sessao, registro.id, registro.unidade_principal_atual_id),
            "conta_id": conta_id,
            "registro": registro,
            "conferencia": conferencia,
            "snapshot": snapshot,
            "pontos_atencao": pontos,
            "catalogo_pontos_nao_reconhecido": catalogo_nao_reconhecido(conteudo_snapshot),
            "links_pontos_atencao": {
                ponto["codigo"]: links_topicos(request, conta_id, ponto["chaves"], registro_id)
                for ponto in pontos
            },
            "blocos_vazios": sorted(set(range(1, 15)) - blocos_com_respostas(conteudo_snapshot)) if "revisao_22" in conteudo_snapshot else None,
            "versao_estrutura": versao_estrutura(conteudo_snapshot),
            "extensao_medidas": conteudo_snapshot.get("extensao_medidas"),
            "extensao_guarda": conteudo_snapshot.get("extensao_guarda"),
            "solicitante": solicitante,
            "respostas": [
                {"id": campo_id, "pergunta": catalogo[campo_id].pergunta, "valor": valor}
                for campo_id, valor in sorted(respostas.items())
                if campo_id in catalogo
            ] + conjuntos_rev22,
            "participantes": snapshot.conteudo.get("form1_integral", {}).get("participantes", []),
            "destinatarios": snapshot.conteudo.get("form1_integral", {}).get("destinatarios_10_2_1", []),
            "comando_devolver_conferencia": str(uuid.uuid4()),
            "comando_confirmar_conferencia": str(uuid.uuid4()),
            "primeiro_ingresso": participacao is None,
            "conferencia_pendente": (
                conferencia.situacao == "aguardando_conferencia_interna_apa"
            ),
        },
    )


@app.post(
    "/registros/{registro_id}/form1-integral/conferencia-interna/devolver"
)
def devolver_conferencia_interna(
    registro_id: str,
    conta_id: str = Form(max_length=50),
    comando_id: str = Form(max_length=64),
    versao_lida: int = Form(ge=1),
    justificativa: str = Form(min_length=1, max_length=2000),
    sessao: Session = Depends(obter_sessao),
):
    resultado = devolver_conferencia_interna_form1_integral(
        sessao, comando_id=comando_id, conta_id=conta_id,
        registro_id=registro_id, versao_lida=versao_lida,
        justificativa=justificativa,
    )
    sessao.commit()
    return _voltar_ao_registro(
        registro_id, conta_id, resultado,
        "FORM 1 devolvido ao ARP para ajustes. A versão apresentada foi preservada.",
        ancora="titulo-conferencia-interna-form1",
        comando_id=comando_id,
    )


@app.post(
    "/registros/{registro_id}/form1-integral/conferencia-interna/confirmar"
)
def confirmar_conferencia_interna(
    registro_id: str,
    conta_id: str = Form(max_length=50),
    comando_id: str = Form(max_length=64),
    versao_lida: int = Form(ge=1),
    sessao: Session = Depends(obter_sessao),
):
    resultado = confirmar_conferencia_interna_form1_integral(
        sessao, comando_id=comando_id, conta_id=conta_id,
        registro_id=registro_id, versao_lida=versao_lida,
    )
    sessao.commit()
    return _voltar_ao_registro(
        registro_id, conta_id, resultado,
        "Conferência interna confirmada. Este ato não submete nem homologa o FORM 1.",
        ancora="titulo-conferencia-interna-form1",
        comando_id=comando_id,
    )


@app.post("/registros/{registro_id}/form1/iniciar")
def iniciar_form1(
    registro_id: str,
    conta_id: str = Form(max_length=50),
    comando_id: str = Form(max_length=64),
    sessao: Session = Depends(obter_sessao),
):
    _, registro = carregar_registro(sessao, conta_id, registro_id)
    if not isinstance(registro, dict):
        return RedirectResponse(url=f"/?{urlencode({'conta_id': conta_id})}", status_code=303)
    resultado = iniciar_preenchimento(
        sessao,
        comando_id=comando_id,
        conta_id=conta_id,
        instrumento_id=registro["form1"]["id"],
    )
    sessao.commit()
    return _voltar_ao_questionario_legado(
        registro_id, conta_id, resultado,
        "Questionário sintético legado iniciado. O rascunho técnico está pronto para preenchimento.",
    )


def _conteudo_form1(finalidade, titulares, dados, compartilhamentos):
    listas = (
        ("categorias de titulares", titulares, CATEGORIAS_TITULARES),
        ("categorias de dados", dados, CATEGORIAS_DADOS),
        ("compartilhamentos", compartilhamentos, DESTINATARIOS_COMPARTILHAMENTO),
    )
    for nome, valores, catalogo in listas:
        if len(valores) != len(set(valores)) or any(valor not in catalogo for valor in valores):
            return None, f"{nome}: a seleção contém opção inválida ou repetida"
    finalidade = finalidade.strip()
    if len(finalidade) > 500:
        return None, "a finalidade deve ter no máximo 500 caracteres"
    return {
        "finalidade": finalidade,
        "categorias_titulares": titulares,
        "categorias_dados": dados,
        "compartilhamentos": compartilhamentos,
    }, None


@app.post("/registros/{registro_id}/form1/salvar")
def salvar_form1(
    registro_id: str,
    conta_id: str = Form(max_length=50),
    comando_id: str = Form(max_length=64),
    versao_lida: int = Form(ge=1),
    finalidade: str = Form(default="", max_length=500),
    categorias_titulares: list[str] | None = Form(default=None),
    categorias_dados: list[str] | None = Form(default=None),
    compartilhamentos: list[str] | None = Form(default=None),
    sessao: Session = Depends(obter_sessao),
):
    _, registro = carregar_registro(sessao, conta_id, registro_id)
    if not isinstance(registro, dict):
        return RedirectResponse(url=f"/?{urlencode({'conta_id': conta_id})}", status_code=303)
    conteudo, problema = _conteudo_form1(
        finalidade,
        categorias_titulares or [],
        categorias_dados or [],
        compartilhamentos or [],
    )
    if problema:
        return _voltar_ao_questionario_legado(
            registro_id, conta_id, {"permitido": False, "motivo": problema}, "",
        )
    resultado = salvar_rascunho(
        sessao,
        comando_id=comando_id,
        conta_id=conta_id,
        instrumento_id=registro["form1"]["id"],
        versao_lida=versao_lida,
        conteudo=conteudo,
    )
    sessao.commit()
    return _voltar_ao_questionario_legado(
        registro_id, conta_id, resultado,
        _mensagem_salvamento(
            resultado, "Rascunho do questionário sintético legado atualizado."
        ),
    )
