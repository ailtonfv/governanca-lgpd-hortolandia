"""Consultas preparadas para a interface, sem regras de negócio nos templates."""

from app.atividade_form1 import atividade_form1, aviso_apresentacao
from app.extensao_medidas_form1 import catalogo_efetivo, versao_estrutura
from app.continuidade_apa import AGUARDANDO_CONFERENTE, conferente_da_apresentacao
from app.apresentacoes_form1 import rotulo_apresentacao
from app.rev18_form1 import TITULO_BLOCO_14
from app.extensao_guarda_form1 import condicoes_guarda, definicao_guarda, usa_guarda

import re

from sqlalchemy import func, or_, select

from app.alertas_operacionais import listar_alertas_operacionais
from app.cartilha_local import secoes_cartilha_disponiveis
from app.ajudas_cartilha_form1 import (
    AJUDAS_ALTERNATIVAS_FORM1,
    AJUDAS_CARTILHA_FORM1,
    VERSAO_CARTILHA_AJUDAS_FORM1,
)
from app.classificacao_catalogo_5_1 import (
    CLASSIFICACOES_CATALOGO_5_1,
    VERSAO_CLASSIFICACAO_CATALOGO_5_1,
)
from app.continuidade_apa import apa_em_exercicio, unidades_em_que_e_apa_atual
from app.rascunho_form1_integral import _respostas_reaproveitadas, CATEGORIAS_MUNICIPAIS_10_2
from app.form1_sintetico import (CATEGORIAS_DADOS, CATEGORIAS_TITULARES,
                                 DESTINATARIOS_COMPARTILHAMENTO)
from app.form1_integral import (CONDICOES_BLOCO_1, CONDICOES_PARTICIPANTE_BLOCO_3,
                                CONDICOES_BLOCO_2, CONDICOES_BLOCO_4, CONDICOES_BLOCO_6, CONDICOES_BLOCO_8,
                                CONDICOES_BLOCO_9,
                                CONDICOES_BLOCO_10,
                                CONDICOES_BLOCO_11,
                                CONDICOES_BLOCO_12,
                                CONDICOES_BLOCO_14,
                                CONDICOES_CANAIS_BLOCO_2,
                                FAIXAS_VOLUME_REV13, IDS_BLOCO_2, IDS_BLOCO_4,
                                IDS_BLOCO_5, IDS_BLOCO_6, IDS_BLOCO_7, IDS_BLOCO_8, IDS_BLOCO_9,
                                IDS_BLOCO_10,
                                IDS_BLOCO_12,
                                IDS_BLOCO_13,
                                IDS_BLOCO_14,
                                IDS_PARTICIPANTE_BLOCO_3,
                                alternativas_outro_por_campo, campos_por_id)
from app.pre_validacao_form1_integral import (
    metadado_visual_obrigatoriedade, pre_validar_form1_integral, perguntas_para_localizacao,
)
from app.modelos import (AtribuicaoForm1Integral, ConferenciaInternaForm1Integral, HistoricoConferenciaForm1Integral, Conta, ContextoAtuacao, Designacao, Evento, Instrumento,
                         Canal, ConfirmacaoCanaisRegistro, ObjetoCanal,
                         ObjetoCatalogo, ObjetoContextoCatalogo, RegistroCanal,
                         UnidadeObjetoCatalogo, Pendencia, Pessoa, ParticipacaoForm2,
                          RascunhoForm1Integral, RascunhoInstrumento, Registro, Unidade,
                          VersaoForm1Integral)


ROTULOS_ESTADO = {
    "encerrado_nao_cabe": "Encerrado — não cabe Registro",
    "em_andamento": "Em andamento",
    "em_validacao": "Em validação",
    "em_execucao": "Em execução",
    "suspenso": "Suspenso",
    "concluido": "Concluído",
    "cancelado": "Cancelado",
}

ROTULOS_ESTADO_FORM1 = {
    "nao_iniciado": "Não iniciado",
    "em_preenchimento": "Em preenchimento",
    "pronto_para_validacao": "Pronto para validação",
    "devolvido_para_ajuste": "Devolvido para ajuste",
    "validado": "Validado",
}

ROTULOS_ALERTA = {
    "CORRECAO_SOLICITADA": "Correção solicitada",
    "PENDENCIA_ATRIBUIDA_A_VOCE": "Pendência atribuída a você",
    "RESPOSTA_AGUARDANDO_DECISAO": "Resposta aguardando decisão",
    "COMPLEMENTACAO_SOLICITADA": "Complementação solicitada",
    "SUBMISSAO_BLOQUEADA": "Submissão bloqueada",
    "PROVIDENCIA_INTERSECRETARIAL_RECEBIDA": "Providência de outra unidade recebida",
    "PROVIDENCIA_INTERSECRETARIAL_ATRIBUIDA_A_VOCE": "Providência atribuída a você",
    "RESPOSTA_INTERSECRETARIAL_AGUARDANDO_DECISAO": "Resposta de outra unidade aguardando decisão",
    "CONCLUSAO_BLOQUEADA": "Conclusão bloqueada",
}


def instrucao_para_interface(campo):
    """Omite apenas a lista impressa que reproduz integralmente as opções."""
    instrucao = campo.instrucao
    partes = re.split(r"[○☐]", instrucao)

    def normalizar(texto):
        return " ".join(texto.split())

    if (
        campo.alternativas
        and len(partes) > 1
        and not partes[0].strip()
        and [normalizar(parte) for parte in partes[1:]]
        == [normalizar(opcao) for opcao in campo.alternativas]
    ):
        return ""
    return instrucao


def rotulo_interface(valor):
    """Rotula a identidade na apresentação, sem modificar o cadastro."""
    from app.identidade_demonstrativa import nomes_em_texto
    return nomes_em_texto("Serviço" if valor == "Servico" else valor)


EVENTOS_SALVAMENTO_BLOCO_FORM1_INTEGRAL = {
    1: "salvar_bloco_1_form1_integral",
    2: "salvar_bloco_2_form1_integral",
    3: "salvar_cabecalho_bloco_3",
    4: "salvar_bloco_4_form1_integral",
    5: "salvar_bloco_5_form1_integral",
    6: "salvar_bloco_6_form1_integral",
    7: "salvar_bloco_7_form1_integral",
    8: "salvar_bloco_8_form1_integral",
    9: "salvar_bloco_9_form1_integral",
    10: "salvar_bloco_10_form1_integral",
    11: "salvar_bloco_11_form1_integral",
    12: "salvar_bloco_12_form1_integral",
    13: "salvar_bloco_13_form1_integral",
    14: "salvar_bloco_14_form1_integral",
}


def _blocos_sem_respostas(conteudo):
    if "revisao_22" in conteudo:
        from app.rev22_form1 import blocos_com_respostas
        salvos = blocos_com_respostas(conteudo)
    else:
        salvos = _blocos_com_respostas_salvas(conteudo)
    return sorted(set(range(1, 15)) - set(salvos))


def _blocos_com_respostas_salvas(conteudo):
    """Distingue conteúdo registrado de mero evento de salvamento vazio."""

    respostas = conteudo.get("respostas", {}) if isinstance(conteudo, dict) else {}
    blocos = set()
    for campo_id, valor in respostas.items():
        prefixo = campo_id.split(".", 1)[0]
        if prefixo.isdigit() and 1 <= int(prefixo) <= 14 and valor not in (None, "", [], {}):
            blocos.add(int(prefixo))
        elif prefixo in {"OUV", "ESIC"} and valor not in (None, "", [], {}):
            blocos.add(2)
    if conteudo.get("participantes"):
        blocos.add(3)
    if conteudo.get("destinatarios_10_2_1"):
        blocos.add(10)
    return sorted(blocos)


def _projetar_painel_progresso_form1_integral(
    sessao, registro_id, pre_validacao, conteudo
):
    """Projeta fatos verificáveis sem criar estado de conclusão ou conformidade."""
    tipos_encontrados = set(sessao.scalars(
        select(Evento.tipo_evento).where(
            Evento.registro_id == registro_id,
            Evento.tipo_evento.in_(EVENTOS_SALVAMENTO_BLOCO_FORM1_INTEGRAL.values()),
        )
    ).all())
    blocos_salvos = [
        bloco for bloco, tipo in EVENTOS_SALVAMENTO_BLOCO_FORM1_INTEGRAL.items()
        if tipo in tipos_encontrados
    ]
    blocos_com_pendencias = {
        int(grupo["bloco"]) for grupo in pre_validacao["por_bloco"]
    }
    blocos_sem_pendencias = [
        bloco for bloco in range(1, 15) if bloco not in blocos_com_pendencias
    ]
    blocos_com_respostas = _blocos_com_respostas_salvas(conteudo)
    proxima_pendencia = next(iter(pre_validacao["incompletos"]), None)
    return {
        "total_blocos": 14,
        "blocos_salvos": blocos_salvos,
        "quantidade_salvos": len(blocos_salvos),
        "blocos_com_respostas_salvas": blocos_com_respostas,
        "quantidade_com_respostas_salvas": len(blocos_com_respostas),
        "blocos_sem_pendencias": blocos_sem_pendencias,
        "quantidade_sem_pendencias": len(blocos_sem_pendencias),
        "pendencias_por_bloco": [
            {"bloco": int(grupo["bloco"]), "quantidade": len(grupo["itens"])}
            for grupo in pre_validacao["por_bloco"]
        ],
        "proxima_pendencia": proxima_pendencia,
        "quantidade_incompletos": pre_validacao["quantidades"]["incompletos"],
        "quantidade_governanca": pre_validacao["quantidades"]["regras_pendentes"],
    }


def _projetar_proxima_providencia_form1_integral(
    *, identidade, arp_atual, pode_editar, rascunho, pre_validacao,
    e_apa_atual=False, conferencia_pendente=False, papel_apa="APA",
    pode_consultar_conferencia=False, devolucao=None, confirmacao=None,
):
    """Orienta a interface usando somente autorização e estado já projetados."""

    papel = (
        papel_apa + " e ARP"
        if e_apa_atual and pode_editar
        else papel_apa
        if e_apa_atual
        else "ARP"
        if pode_editar
        else "Consulta"
    )

    if conferencia_pendente and pode_consultar_conferencia:
        return {
            "tipo": "conferir",
            "rotulo": "Consultar levantamento recebido",
            "descricao": (
                "O ARP apresentou uma versão do levantamento para conferência interna. "
                "Consulte exatamente o snapshot recebido; esta ação não conclui nem "
                "submete institucionalmente o FORM 1."
            ),
            "retomada": None,
            "papel": papel,
        }

    if conferencia_pendente:
        return {
            "tipo": "aguardar_conferencia",
            "rotulo": None,
            "descricao": (
                "A versão atual foi apresentada ao APA para conferência interna. "
                "Aguarde a devolução ou a futura decisão correspondente; nenhuma "
                "submissão institucional foi realizada."
            ),
            "retomada": None,
            "papel": papel,
        }

    if confirmacao is not None:
        return {
            "tipo": "conferencia_confirmada",
            "rotulo": None,
            "descricao": (
                f"O APA confirmou a {confirmacao['rotulo_apresentacao']}. "
                "Este ato não representa submissão ou homologação institucional."
            ),
            "retomada": None,
            "papel": papel,
        }

    if pode_editar and devolucao is not None:
        retomada = next(
            (
                {
                    "campo_id": item["campo_id"],
                    "bloco": item["bloco"],
                    "etapa": item["etapa"],
                    "destino_tipo": item["destino_tipo"],
                }
                for item in pre_validacao["incompletos"]
                if item["destino_navegavel"]
            ),
            None,
        )
        return {
            "tipo": "corrigir",
            "rotulo": "Corrigir FORM 1",
            "descricao": (
                f"O APA devolveu a {devolucao['rotulo_apresentacao']} "
                f"para ajustes. Justificativa: {devolucao['justificativa']}"
            ),
            "retomada": retomada,
            "papel": papel,
        }

    if pode_editar and rascunho is None:
        return {
            "tipo": "iniciar",
            "rotulo": "Preencher FORM 1",
            "descricao": (
                "Você é o ARP atual e possui autorização vigente. "
                "Inicie o rascunho para acessar a primeira pergunta."
            ),
            "retomada": None,
            "papel": papel,
        }
    if pode_editar:
        retomada = next(
            (
                {
                    "campo_id": item["campo_id"],
                    "bloco": item["bloco"],
                    "etapa": item["etapa"],
                    "destino_tipo": item["destino_tipo"],
                }
                for item in pre_validacao["incompletos"]
                if item["destino_navegavel"]
            ),
            None,
        )
        descricao = (
            f"Retome pela primeira pendência ativa: pergunta {retomada['campo_id']} "
            f"do Bloco {retomada['bloco']}."
            if retomada is not None
            else "Continue o preenchimento. Quando terminar, apresente ao APA para conferência."
        )
        return {
            "tipo": "continuar",
            "rotulo": "Preencher FORM 1",
            "descricao": descricao,
            "retomada": retomada,
            "papel": papel,
        }
    if e_apa_atual and arp_atual is not None and rascunho is not None:
        return {
            "tipo": "consultar",
            "rotulo": "Consultar FORM 1 Integral",
            "descricao": (
                f"Este FORM 1 está sob responsabilidade da matrícula {arp_atual.matricula} · "
                f"{rotulo_interface(arp_atual.nome)}. Você pode consultar o levantamento "
                "em modo somente leitura e aguardará sua apresentação para conferência."
            ),
            "retomada": None,
            "papel": papel,
        }
    if arp_atual is None:
        descricao = (
            "O APA deverá assumir o preenchimento ou designar um Agente Responsável "
            "pelo Preenchimento (ARP) antes que o rascunho possa ser iniciado."
        )
    elif arp_atual.id != identidade["pessoa_id"]:
        descricao = (
            f"O ARP atual é a matrícula {arp_atual.matricula} · "
            f"{rotulo_interface(arp_atual.nome)}. "
            "Somente essa pessoa, com designação vigente de preenchedor, pode iniciar "
            "ou continuar o FORM 1."
        )
    else:
        descricao = (
            "Você está indicado como ARP, mas não possui designação vigente de "
            "preenchedor nesta Secretaria. Nenhuma ação de preenchimento está disponível."
        )
    return {
        "tipo": "indisponivel",
        "rotulo": None,
        "descricao": descricao,
        "retomada": None,
        "papel": papel,
    }


def _ultimo_historico_conferencia(sessao, registro_id):
    return sessao.scalars(
        select(HistoricoConferenciaForm1Integral)
        .where(HistoricoConferenciaForm1Integral.registro_id == registro_id)
        .order_by(HistoricoConferenciaForm1Integral.numero_apresentacao.desc())
        .limit(1)
    ).first()


def projetar_fluxo_conferencia(sessao, registro_id, unidade_id):
    """Resumo de leitura para telas já autorizadas; não atribui tarefas/permissões."""
    from app.atividade_form1 import atividade_form1
    trabalho = atividade_form1(sessao, registro_id)
    historico = _ultimo_historico_conferencia(sessao, registro_id)
    pendente = sessao.get(ConferenciaInternaForm1Integral, registro_id)
    atribuicao = sessao.get(AtribuicaoForm1Integral, registro_id)
    rascunho = sessao.get(RascunhoForm1Integral, registro_id)
    exercicio = apa_em_exercicio(sessao, unidade_id)

    def rotulo(pessoa_id, papel):
        pessoa = sessao.get(Pessoa, pessoa_id) if pessoa_id else None
        return (f"{pessoa.matricula} — {rotulo_interface(pessoa.nome)} ({papel})"
                if pessoa else f"{papel} não identificado no cadastro vigente")

    papel_em_exercicio = "APA titular" if exercicio and exercicio["modalidade"] == "titular" else "APA suplente"
    apa = rotulo(exercicio["pessoa_id"] if exercicio else None, papel_em_exercicio if exercicio else "APA")
    arp = rotulo(atribuicao.arp_atual_id if atribuicao else None, "ARP")
    situacao = pendente.situacao if pendente else historico.situacao if historico else None
    atual, estado, proxima, responsavel = (
        "preencher", "Em preenchimento" if trabalho['iniciado'] else "Não iniciado",
        "O ARP preenche e pode apresentar uma versão, mesmo incompleta, quando autorizado.", arp,
    )
    if atribuicao is None:
        proxima, responsavel = "O APA precisa definir quem preencherá o FORM 1.", apa
    if situacao == "aguardando_conferencia_interna_apa":
        atual, estado, proxima, responsavel = (
            "conferir", "Aguardando conferência interna",
            "O APA consulta a versão apresentada e escolhe confirmar a conferência ou devolver para ajustes.", apa,
        )
    elif situacao == "devolvida_para_ajustes":
        atual, estado, proxima, responsavel = (
            "devolver", "Devolvida para ajustes",
            "O ARP consulta a justificativa, corrige, salva e pode reapresentar uma nova versão quando autorizado.", arp,
        )
    elif situacao == "conferencia_interna_confirmada":
        atual, estado, proxima, responsavel = (
            "confirmar", "Conferência interna confirmada",
            "Não há decisão de conferência pendente para esta apresentação. A versão confirmada permanece no histórico; eventual continuidade do preenchimento respeita as ações e permissões já disponíveis.",
            "Sem providência de conferência pendente",
        )
    devolucao_anterior = sessao.scalar(select(HistoricoConferenciaForm1Integral.devolvida_em).where(
        HistoricoConferenciaForm1Integral.registro_id == registro_id,
        HistoricoConferenciaForm1Integral.numero_apresentacao < historico.numero_apresentacao
    ).order_by(HistoricoConferenciaForm1Integral.numero_apresentacao.desc()).limit(1)) if historico and historico.numero_apresentacao > 1 else None
    referencia = pendente or historico
    papel_apresentante = sessao.scalar(select(Designacao.tipo_apa).where(
        Designacao.unidade_id == unidade_id, Designacao.pessoa_id == referencia.solicitada_por_id,
        Designacao.papel == "responsavel_registro", Designacao.ativa.is_(True)
    ).limit(1)) if referencia else None
    papel_conferente = {"titular": "APA suplente", "suplente": "APA titular"}.get(papel_apresentante, "APA")
    if pendente:
        conferente = conferente_da_apresentacao(sessao, sessao.get(Registro, registro_id), pendente)
        responsavel = rotulo(conferente, papel_conferente) if conferente else AGUARDANDO_CONFERENTE
        if papel_apresentante and conferente:
            estado = f"Aguardando conferência do {papel_conferente}"
            proxima = f"A conferência cabe ao {papel_conferente}, {sessao.get(Pessoa, conferente).nome} (G-17)."
        if not conferente:
            estado = proxima = AGUARDANDO_CONFERENTE
    referencia = pendente or historico
    atividades = [
        (trabalho['ultimo'].ocorrido_em if trabalho['ultimo'] else None, "Rascunho salvo"),
        (referencia.solicitada_em if referencia else None, "Versão apresentada"),
        (historico.devolvida_em if historico else None, "Devolução para ajustes"),
        (historico.confirmada_em if historico else None, "Conferência confirmada"),
    ]
    ultima = max((a for a in atividades if a[0] is not None), default=None)
    lacrada = sessao.get(VersaoForm1Integral, referencia.snapshot_id) if referencia else None
    versao_anterior = False
    if lacrada:
        from app.rev22_form1 import LACRE
        revisao = lacrada.conteudo.get('form1_integral', {}).get('revisao_22', {})
        versao_anterior = revisao.get('catalogo_sha256') != LACRE
    return {
        "ultima_atividade": ultima,
        "salvamentos": trabalho['salvamentos'],
        "desde": pendente.solicitada_em if pendente else
                 (historico.confirmada_em or historico.devolvida_em or historico.solicitada_em) if historico else
                 trabalho['primeiro'].ocorrido_em if trabalho['primeiro'] else sessao.get(Registro,registro_id).criado_em,
        "blocos_com_respostas": len(_blocos_com_respostas_salvas(rascunho.conteudo)) if rascunho and trabalho['iniciado'] else 0,
        "versao_anterior": versao_anterior,
        "iniciado_pelo_servidor": trabalho['iniciado'],
        "devolucao_anterior": devolucao_anterior,
        "apresentada_em": referencia.solicitada_em if referencia else None,
        "atual": atual, "estado": estado, "proxima": proxima, "responsavel": responsavel,
        "apa": apa, "arp": arp, "papel_conferente": papel_conferente,
        "papel_apresentante": papel_apresentante, "apresentante_id": referencia.solicitada_por_id if referencia else None,
        "confirmador_id": historico.confirmada_por_id if historico else None,
        "rotulo_apresentacao": rotulo_apresentacao(historico) if historico else None,
        "versao": referencia.versao_rascunho if referencia else None,
        "versao_atual": rascunho.versao_rascunho if rascunho else None,
        "tem_historico": historico is not None,
        "decidida_por": (
            rotulo(historico.confirmada_por_id, papel_conferente) if atual == "confirmar"
            else rotulo(historico.devolvida_por_id, papel_conferente) if atual == "devolver" else None
        ),
        "decidida_em": (
            historico.confirmada_em if atual == "confirmar"
            else historico.devolvida_em if atual == "devolver" else None
        ),
    }


def _devolucao_para_interface(sessao, registro_id):
    historico = _ultimo_historico_conferencia(sessao, registro_id)
    if historico is None or historico.situacao != "devolvida_para_ajustes":
        return None
    devolvedor = sessao.get(Pessoa, historico.devolvida_por_id)
    return {
        "rotulo_apresentacao": rotulo_apresentacao(historico),
        "numero_apresentacao": historico.numero_apresentacao,
        "snapshot_id": historico.snapshot_id,
        "versao_rascunho": historico.versao_rascunho,
        "justificativa": historico.justificativa_devolucao,
        "devolvida_em": historico.devolvida_em,
        "devolvida_por": (
            historico.devolvida_por_id
            if devolvedor is None
            else f"{devolvedor.matricula} · {rotulo_interface(devolvedor.nome)}"
        ),
    }


def _confirmacao_para_interface(sessao, registro_id):
    historico = _ultimo_historico_conferencia(sessao, registro_id)
    if historico is None or historico.situacao != "conferencia_interna_confirmada":
        return None
    confirmador = sessao.get(Pessoa, historico.confirmada_por_id)
    return {
        "rotulo_apresentacao": rotulo_apresentacao(historico),
        "numero_apresentacao": historico.numero_apresentacao,
        "snapshot_id": historico.snapshot_id,
        "versao_rascunho": historico.versao_rascunho,
        "confirmada_em": historico.confirmada_em,
        "confirmada_por": (
            historico.confirmada_por_id
            if confirmador is None
            else f"{confirmador.matricula} · {rotulo_interface(confirmador.nome)}"
        ),
    }


def _pode_editar_form1_integral(identidade, atribuicao, registro):
    """Reutiliza a autorização vigente sem criar uma permissão de painel."""

    return bool(
        atribuicao is not None
        and atribuicao.arp_atual_id == identidade["pessoa_id"]
        and any(
            item["unidade_id"] == registro.unidade_principal_atual_id
            and item["papel"] == "preenchedor"
            for item in identidade["designacoes"]
        )
    )


def _pre_validar_rascunho_integral(
    rascunho, *, arp_atual, confirmacao_canais, canais_registro, conteudo_inicial=None
):
    """Mantém painel e detalhe sobre a mesma pré-validação consultiva."""

    if rascunho is None and conteudo_inicial is None:
        return None
    return pre_validar_form1_integral(
        rascunho.conteudo if rascunho is not None else conteudo_inicial,
        nome_institucional=None if arp_atual is None else arp_atual.nome,
        cargo_funcao=None,
        email_institucional=None,
        respostas_somente_leitura=(
            {} if confirmacao_canais is None else {
                "2.1": [
                    item.classificacao_form1_snapshot
                    for item in canais_registro
                    if item.classificacao_form1_snapshot
                ]
            }
        ),
    )


def _identidade(sessao, conta_id, *, vinculos_vigentes=False):
    conta = sessao.get(Conta, conta_id)
    if conta is None or not conta.ativa:
        return None
    pessoa = sessao.get(Pessoa, conta.pessoa_id)
    if pessoa is None or not pessoa.ativa:
        return None

    consulta = (
        select(Designacao.papel, Unidade.id, Unidade.nome)
        .join(Unidade, Unidade.id == Designacao.unidade_id)
        .where(Designacao.pessoa_id == pessoa.id, Designacao.ativa.is_(True))
        .order_by(Unidade.nome, Designacao.papel)
    )
    if vinculos_vigentes:
        consulta = consulta.where(
            Unidade.ativa.is_(True),
            or_(Designacao.vigente_de.is_(None), Designacao.vigente_de <= func.now()),
            or_(Designacao.vigente_ate.is_(None), Designacao.vigente_ate > func.now()),
        )
    designacoes = sessao.execute(consulta).all()
    return {
        "conta_id": conta.id,
        "pessoa_id": pessoa.id,
        "matricula": pessoa.matricula,
        "nome": rotulo_interface(pessoa.nome),
        "designacoes": [
            {"papel": papel, "unidade_id": unidade_id, "unidade": unidade}
            for papel, unidade_id, unidade in designacoes
        ],
    }


def usuarios_demonstracao(sessao, conta_atual):
    """Opções enriquecidas para o passeio da demonstração; remover no login real."""
    from app.modelos import Conta, Designacao, Pessoa, Unidade
    from app.fila_form2 import agora
    from sqlalchemy import or_, select

    rotulos = {"responsavel_registro": "APA", "preenchedor": "ARP",
               "aal_form2": "AAL", "gestor_fila": "gestor da fila",
               "juridico_form2": "Jurídico", "governanca_protecao_dados": "DPO", "curador": "Curador", "demo34_gabinete":"Gabinete do Prefeito", "demo34_secretario":"Secretário(a)", "demo34_verificador":"Verificador do Comitê", "demo34_relator":"Relator do Comitê"}
    momento = agora()
    papeis = {}
    for d in sessao.scalars(select(Designacao).join(Unidade).where(
            Unidade.ativa.is_(True), Designacao.ativa.is_(True),
            or_(Designacao.vigente_de.is_(None), Designacao.vigente_de <= momento),
            or_(Designacao.vigente_ate.is_(None), Designacao.vigente_ate > momento))):
        if d.papel not in rotulos or (d.papel == "responsavel_registro" and not d.tipo_apa):
            continue
        nome = rotulos[d.papel]
        if d.papel == "responsavel_registro" and d.tipo_apa:
            nome += " " + d.tipo_apa
        papeis.setdefault(d.pessoa_id, set()).add(nome)
    from app.identidade_demonstrativa import dados_reais_demonstracao, identidade_demonstrativa
    reais = dados_reais_demonstracao()
    consulta_contas = select(Conta, Pessoa).join(Pessoa).where(Conta.ativa.is_(True), Pessoa.ativa.is_(True))
    if not reais:
        consulta_contas = consulta_contas.where(Pessoa.matricula.like("MAT-FICT-%"))
    usuarios = {}
    for conta, pessoa in sessao.execute(consulta_contas.order_by(Pessoa.matricula, Conta.id)):
        if pessoa.id=='PESSOA-DEMO34-PREF':continue
        if pessoa.id not in usuarios or conta.id == conta_atual:
            funcoes = " · ".join(sorted(papeis.get(pessoa.id, ()))) or "sem papel institucional vigente"
            identidade = _identidade(sessao, conta.id, vinculos_vigentes=True)
            ids_visiveis = _ids_visiveis(sessao, identidade) if identidade else set()
            codigos = sessao.scalars(
                select(Registro.codigo_lgpd)
                .where(Registro.id.in_(ids_visiveis))
                .order_by(Registro.codigo_lgpd)
            ).all() if ids_visiveis else []
            numeros = " · ".join(codigo.rsplit("-", 1)[-1] for codigo in codigos) or "sem Registro associado"
            if reais:
                secretarias = sorted({v['unidade'] for v in identidade['designacoes']})
                usuarios[pessoa.id] = (conta.id, f"{identidade_demonstrativa(pessoa.nome)} — {pessoa.matricula} — {', '.join(secretarias)} — {funcoes} — {numeros}")
            else:
                usuarios[pessoa.id] = (conta.id, f"{pessoa.matricula} · {pessoa.nome} — {funcoes} — {numeros}")
    return list(usuarios.values())


def carregar_central(sessao, conta_id):
    identidade = _identidade(sessao, conta_id, vinculos_vigentes=True)
    if identidade is None:
        return None
    secretarias = {}
    for vinculo in identidade["designacoes"]:
        unidade_id = vinculo["unidade_id"]
        if unidade_id in secretarias:
            continue
        exercicio = apa_em_exercicio(sessao, unidade_id)
        apa = sessao.get(Pessoa, exercicio["pessoa_id"]) if exercicio else None
        secretarias[unidade_id] = {
            "id": unidade_id, "nome": vinculo["unidade"],
            "apa": f"{apa.matricula} — {rotulo_interface(apa.nome)}" if apa and apa.ativa else None,
            "modalidade_apa": exercicio["modalidade"] if exercicio else None,
        }
    unidades_apa = select(Designacao.unidade_id).where(
        Designacao.pessoa_id == identidade["pessoa_id"],
        Designacao.papel == "responsavel_registro", Designacao.ativa.is_(True))
    pendentes = sessao.execute(select(Registro, ConferenciaInternaForm1Integral)
        .join(ConferenciaInternaForm1Integral, ConferenciaInternaForm1Integral.registro_id == Registro.id)
        .where(Registro.unidade_principal_atual_id.in_(unidades_apa)).order_by(Registro.codigo_lgpd))
    a_conferir = [registro for registro, pendente in pendentes
                  if conferente_da_apresentacao(sessao, registro, pendente) == identidade["pessoa_id"]]
    return {"identidade": identidade, "secretarias": secretarias, "a_conferir": a_conferir, "unidades_conferencia": {r.unidade_principal_atual_id: sessao.get(Unidade,r.unidade_principal_atual_id).nome for r in a_conferir}}


def _ids_visiveis(sessao, identidade, secretaria_id=None):
    """Registros da unidade da pessoa ou alcançados por pendência vigente."""
    vinculos = [item for item in identidade["designacoes"]
                if secretaria_id is None or item["unidade_id"] == secretaria_id]
    unidades = {item["unidade_id"] for item in vinculos}
    unidades_pendencia = {
        item["unidade_id"]
        for item in vinculos
        if item["papel"] in {"agente_pendencia", "preenchedor", "validador"}
    }
    ids = set(sessao.scalars(
        select(Registro.id).where(Registro.unidade_principal_atual_id.in_(unidades))
    ).all()) if unidades else set()

    pendencias = sessao.scalars(
        select(Pendencia).where(Pendencia.estado.not_in({"encerrada", "cancelada"}))
    ).all()
    for pendencia in pendencias:
        participa = (
            pendencia.responsavel_atual_id == identidade["pessoa_id"]
            or pendencia.unidade_destino_id in unidades_pendencia
            or pendencia.unidade_origem_id in unidades_pendencia
        )
        if participa and (secretaria_id is None or pendencia.registro_id in ids
                          or secretaria_id in (pendencia.unidade_origem_id, pendencia.unidade_destino_id)):
            ids.add(pendencia.registro_id)
    return ids


def pode_consultar_registro(sessao, conta_id, registro_id):
    """Mesma visibilidade do painel/detalhes, sem conceder acesso pelo FORM 2."""
    identidade = _identidade(sessao, conta_id)
    return bool(identidade and registro_id in _ids_visiveis(sessao, identidade))


def _resumo_registro(registro, unidade, sessao):
    contexto=sessao.get(ContextoAtuacao,registro.contexto_atuacao_id)
    return {
        "id": registro.id,
        "codigo_lgpd": registro.codigo_lgpd,
        "titulo": rotulo_interface(registro.titulo_objeto),
        "tipo": rotulo_interface(registro.tipo_objeto.capitalize()),
        "estado": ROTULOS_ESTADO.get(registro.estado_atual, registro.estado_atual),
        "estado_codigo": registro.estado_atual,
        "unidade": unidade.nome,
        "unidade_id": registro.unidade_principal_atual_id,
        "contexto_id": registro.contexto_atuacao_id,
        "contexto_nome": contexto.nome if contexto else "",
        "ciclo": registro.ciclo_atual,
    }


def carregar_painel(sessao, conta_id, *, secretaria_id=None):
    from app.pontos_atencao_form1 import contagem_pontos_de_risco

    identidade = _identidade(sessao, conta_id, vinculos_vigentes=secretaria_id is not None)
    if identidade is None:
        return None
    if secretaria_id is not None and not any(
        item["unidade_id"] == secretaria_id for item in identidade["designacoes"]
    ):
        return None
    ids = _ids_visiveis(sessao, identidade, secretaria_id)
    linhas = sessao.execute(
        select(Registro, Unidade)
        .join(Unidade, Unidade.id == Registro.unidade_principal_atual_id)
        .where(Registro.id.in_(ids))
        .order_by(Registro.codigo_lgpd)
    ).all() if ids else []
    registros = [_resumo_registro(registro, unidade, sessao) for registro, unidade in linhas]

    proximas_providencias_form1 = []
    proximas_conferencias_form1 = []
    preenchimentos_arp = {}
    devolucoes_atribuidas = set()
    for registro, unidade in linhas:
        atribuicao = sessao.get(AtribuicaoForm1Integral, registro.id)
        if not _pode_editar_form1_integral(identidade, atribuicao, registro):
            continue
        rascunho = sessao.get(RascunhoForm1Integral, registro.id)
        arp_atual = sessao.get(Pessoa, atribuicao.arp_atual_id)
        confirmacao_canais = sessao.get(ConfirmacaoCanaisRegistro, registro.id)
        canais_registro = sessao.scalars(
            select(RegistroCanal)
            .where(RegistroCanal.registro_id == registro.id)
            .order_by(RegistroCanal.canal_nome_snapshot)
        ).all() if confirmacao_canais is not None else []
        pre_validacao = _pre_validar_rascunho_integral(
            rascunho,
            arp_atual=arp_atual,
            confirmacao_canais=confirmacao_canais,
            canais_registro=canais_registro,
            # Mesmas respostas reaproveitadas da abertura, sem iniciar ou salvar rascunho.
            conteudo_inicial={"respostas": _respostas_reaproveitadas(registro)},
        )
        primeira = next((p for p in pre_validacao["incompletos"] if p["destino_navegavel"]), None)
        blocos_vazios = _blocos_sem_respostas(rascunho.conteudo if rascunho else {})
        from app.atividade_form1 import atividade_form1
        iniciado_pelo_servidor = atividade_form1(sessao,registro.id)['iniciado']
        preenchimentos_arp[registro.id] = {
            "blocos_vazios": blocos_vazios if iniciado_pelo_servidor else list(range(1,15)),
            "quantidade": pre_validacao["quantidades"]["incompletos"],
            "nao_iniciado": not iniciado_pelo_servidor,
            "ancora": f"titulo-bloco-{primeira['bloco']}" if primeira else "titulo-bloco-1",
        }
        conferencia = sessao.get(ConferenciaInternaForm1Integral, registro.id)
        if conferencia is not None:
            continue
        confirmacao = _confirmacao_para_interface(sessao, registro.id)
        if confirmacao is not None:
            continue
        devolucao = _devolucao_para_interface(sessao, registro.id)
        if devolucao is not None:
            devolucoes_atribuidas.add(registro.id)
        proxima = _projetar_proxima_providencia_form1_integral(
            identidade=identidade,
            arp_atual=arp_atual,
            pode_editar=True,
            rascunho=rascunho,
            pre_validacao=pre_validacao,
            devolucao=devolucao,
        )
        retomada = proxima["retomada"]
        proximas_providencias_form1.append({
            "registro_id": registro.id,
            "codigo_lgpd": registro.codigo_lgpd,
            "tipo": rotulo_interface(registro.tipo_objeto.capitalize()),
            "titulo": rotulo_interface(registro.titulo_objeto),
            "situacao": (
                "Não iniciado" if not iniciado_pelo_servidor
                else "Devolvido para ajustes" if proxima["tipo"] == "corrigir"
                else "Em preenchimento"
            ),
            "quantidade_pendencias": (
                None
                if rascunho is None
                else pre_validacao["quantidades"]["incompletos"]
            ),
            "acao_rotulo": proxima["rotulo"],
            "acao_tipo": proxima["tipo"],
            "justificativa_devolucao": (
                None if devolucao is None else devolucao["justificativa"]
            ),
            "ancora": (
                f"titulo-bloco-{retomada['bloco']}"
                if retomada is not None
                else (
                    "titulo-form1-integral"
                    if proxima["tipo"] == "iniciar"
                    else "titulo-pre-validacao-form1"
                )
            ),
        })

    for registro, unidade in linhas:
        conferencia = sessao.get(ConferenciaInternaForm1Integral, registro.id)
        if not conferencia or conferente_da_apresentacao(sessao, registro, conferencia) != identidade["pessoa_id"]:
            continue
        snapshot = sessao.get(VersaoForm1Integral, conferencia.snapshot_id)
        solicitante = sessao.get(Pessoa, conferencia.solicitada_por_id)
        blocos_vazios = _blocos_sem_respostas(snapshot.conteudo.get("form1_integral", {}))
        proximas_conferencias_form1.append({
            "registro_id": registro.id,
            "codigo_lgpd": registro.codigo_lgpd,
            "tipo": rotulo_interface(registro.tipo_objeto.capitalize()),
            "titulo": rotulo_interface(registro.titulo_objeto),
            "situacao": "FORM 1 aguardando conferência interna",
            "numero_snapshot": snapshot.numero,
            "versao_rascunho": conferencia.versao_rascunho,
            "blocos_vazios": blocos_vazios,
        })

    resumos_por_id = {item["id"]: item for item in registros}
    alertas = listar_alertas_operacionais(sessao, conta_id)
    if secretaria_id is not None:
        alertas = [alerta for alerta in alertas if alerta["registro_id"] in ids]
    for alerta in alertas:
        resumo = resumos_por_id.get(alerta["registro_id"])
        instrumento = (
            sessao.get(Instrumento, alerta["instrumento_id"])
            if alerta["instrumento_id"] is not None else None
        )
        alerta["rotulo"] = ROTULOS_ALERTA.get(alerta["codigo"], alerta["codigo"])
        alerta["codigo_lgpd"] = (
            resumo["codigo_lgpd"] if resumo is not None else "Registro relacionado"
        )
        alerta["tipo"] = resumo["tipo"] if resumo is not None else "Objeto"
        alerta["titulo"] = resumo["titulo"] if resumo is not None else "Mapeamento relacionado"
        alerta["formulario"] = (
            f"FORM {instrumento.tipo_instrumento.removeprefix('FORM')}"
            if instrumento is not None else "Providência institucional"
        )
        alerta["situacao"] = (
            ROTULOS_ESTADO_FORM1.get(
                instrumento.estado_instrumento,
                instrumento.estado_instrumento.replace("_", " ").capitalize(),
            )
            if instrumento is not None else "Ação institucional pendente"
        )
    quantidade_registros_com_providencias = len({
        item["registro_id"] for item in proximas_providencias_form1
    } | {
        item["registro_id"] for item in proximas_conferencias_form1
    } | {
        item["registro_id"] for item in alertas
    })

    providencias_por_registro = {item["id"]: [] for item in registros}
    for item in proximas_providencias_form1:
        providencias_por_registro[item["registro_id"]].append({
            "categoria": "preenchimento_form1",
            "formulario": "FORM 1",
            "situacao": item["situacao"],
            "quantidade_pendencias": item["quantidade_pendencias"],
            "acao_rotulo": item["acao_rotulo"],
            "acao_tipo": item["acao_tipo"],
            "ancora": item["ancora"],
            "justificativa_devolucao": item.get("justificativa_devolucao"),
            "responsavel": (
                f"{identidade['matricula']} · {identidade['nome']} (ARP)"
            ),
        })
    for item in proximas_conferencias_form1:
        providencias_por_registro[item["registro_id"]].append({
            "categoria": "conferencia_form1",
            "formulario": "FORM 1",
            "situacao": item["situacao"],
            "blocos_vazios": item["blocos_vazios"],
            "acao_rotulo": "Conferir levantamento",
            "responsavel": (
                f"{identidade['matricula']} · {identidade['nome']} (APA)"
            ),
        })
    for alerta in alertas:
        if alerta["registro_id"] not in providencias_por_registro:
            continue
        providencias_por_registro[alerta["registro_id"]].append({
            "categoria": "alerta",
            "formulario": alerta["formulario"],
            "situacao": alerta["situacao"],
            "acao_rotulo": "Ver providência no Registro",
            "rotulo": alerta["rotulo"],
            "nivel": alerta["nivel"],
            "quantidade_pendencias": None,
            "responsavel": (
                f"{identidade['matricula']} · {identidade['nome']}"
            ),
        })

    unidades_apa = unidades_em_que_e_apa_atual(sessao, identidade["pessoa_id"])
    entradas_form2 = dict(sessao.execute(
        select(ParticipacaoForm2.registro_id, func.min(ParticipacaoForm2.entrada_em)).where(
            ParticipacaoForm2.registro_id.in_([r["id"] for r in registros]),
            ParticipacaoForm2.tipo == "principal",
        ).group_by(ParticipacaoForm2.registro_id)
    ).all())
    for resumo in registros:
        registro_id = resumo["id"]
        resumo["ingresso_form2"] = entradas_form2.get(registro_id) if resumo["unidade_id"] in unidades_apa else None
        resumo["fluxo_conferencia"] = projetar_fluxo_conferencia(sessao, registro_id, resumo["unidade_id"])
        resumo["providencias"] = providencias_por_registro[registro_id]
        resumo["preenchimento_arp"] = preenchimentos_arp.get(registro_id)
        atribuicao = sessao.get(AtribuicaoForm1Integral, registro_id)
        rascunho = sessao.get(RascunhoForm1Integral, registro_id)
        conferencia = sessao.get(ConferenciaInternaForm1Integral, registro_id)
        confirmacao = _confirmacao_para_interface(sessao, registro_id)
        resumo["pontos_de_risco"] = contagem_pontos_de_risco(rascunho.conteudo) if rascunho else None
        resumo["responsavel_proxima_etapa"] = None
        if conferencia is not None:
            resumo["situacao_form1_integral"] = resumo["fluxo_conferencia"]["estado"]
            conferente_id = conferente_da_apresentacao(sessao, sessao.get(Registro, registro_id), conferencia)
            pessoa = sessao.get(Pessoa, conferente_id) if conferente_id else None
            resumo["responsavel_proxima_etapa"] = (
                f"{pessoa.matricula} · {rotulo_interface(pessoa.nome)} (APA)"
                if pessoa else AGUARDANDO_CONFERENTE
            )
        elif confirmacao is not None:
            resumo["situacao_form1_integral"] = "Conferência interna confirmada"
        elif resumo["fluxo_conferencia"]["iniciado_pelo_servidor"]:
            resumo["situacao_form1_integral"] = "Em preenchimento"
        elif atribuicao is not None:
            resumo["situacao_form1_integral"] = "Não iniciado"
        else:
            resumo["situacao_form1_integral"] = "Aguardando definição do ARP"

        if atribuicao is not None and resumo["responsavel_proxima_etapa"] is None:
            arp_atual = sessao.get(Pessoa, atribuicao.arp_atual_id)
            if arp_atual is not None:
                resumo["responsavel_proxima_etapa"] = (
                    f"{arp_atual.matricula} · {rotulo_interface(arp_atual.nome)} (ARP)"
                )
    from app.etapa_registro import etapa_atual
    for resumo in registros:
        resumo['etapa_atual'] = etapa_atual(sessao, sessao.get(Registro, resumo['id']), conta_id, resumo['fluxo_conferencia'])
        resumo['responsavel_proxima_etapa'] = resumo['etapa_atual']['responsavel']
    pode_criar_registro = bool(unidades_apa) if secretaria_id is None else secretaria_id in unidades_apa
    return {
        "identidade": identidade,
        "registros": registros,
        "alertas": alertas,
        "proximas_providencias_form1": proximas_providencias_form1,
        "proximas_conferencias_form1": proximas_conferencias_form1,
        "quantidade_registros_com_providencias": quantidade_registros_com_providencias,
        "quantidade_providencias_conferencia": len(devolucoes_atribuidas | {
            item["registro_id"] for item in proximas_conferencias_form1
        }),
        "quantidade_campos_obrigatorios_pendentes": sum(
            item["quantidade"] for item in preenchimentos_arp.values()
        ),
        "pode_criar_registro": pode_criar_registro,
    }


def carregar_conflitos_duplicidade_visiveis(sessao, conta_id, codigos):
    """Projeta somente Registros conflitantes que a identidade pode consultar."""

    identidade = _identidade(sessao, conta_id)
    if identidade is None or not codigos:
        return []
    ids_visiveis = _ids_visiveis(sessao, identidade)
    if not ids_visiveis:
        return []
    linhas = sessao.execute(
        select(Registro, Unidade, ContextoAtuacao)
        .join(Unidade, Unidade.id == Registro.unidade_principal_atual_id)
        .join(ContextoAtuacao, ContextoAtuacao.id == Registro.contexto_atuacao_id)
        .where(
            Registro.id.in_(ids_visiveis),
            Registro.codigo_lgpd.in_(set(codigos)),
        )
        .order_by(Registro.codigo_lgpd)
    ).all()
    return [
        {
            **_resumo_registro(registro, unidade, sessao),
            "contexto_nome": contexto.nome,
        }
        for registro, unidade, contexto in linhas
    ]


def carregar_opcoes_novo_registro(sessao, conta_id):
    """Catálogos e unidades em que a pessoa pode criar um Registro pelo G1."""
    identidade = _identidade(sessao, conta_id)
    if identidade is None:
        return None
    unidades_apa = unidades_em_que_e_apa_atual(sessao, identidade["pessoa_id"])
    unidades = []
    vistos = set()
    for item in identidade["designacoes"]:
        if item["unidade_id"] in unidades_apa and item["unidade_id"] not in vistos:
            vistos.add(item["unidade_id"])
            unidades.append({"id": item["unidade_id"], "nome": item["unidade"]})
    linhas_objetos = sessao.execute(
        select(ObjetoCatalogo, UnidadeObjetoCatalogo.unidade_id)
        .join(UnidadeObjetoCatalogo, UnidadeObjetoCatalogo.objeto_id == ObjetoCatalogo.id)
        .where(
            ObjetoCatalogo.ativo.is_(True),
            UnidadeObjetoCatalogo.unidade_id.in_(vistos),
            UnidadeObjetoCatalogo.papel == "RESPONSAVEL",
            UnidadeObjetoCatalogo.vigente_ate.is_(None),
        )
        .order_by(ObjetoCatalogo.tipo_objeto, ObjetoCatalogo.nome_canonico)
    ).all() if vistos else []
    objetos_por_id = {}
    for objeto, unidade_id in linhas_objetos:
        item = objetos_por_id.setdefault(objeto.id, {
            "id": objeto.id,
            "tipo_objeto": objeto.tipo_objeto,
            "nome_canonico": objeto.nome_canonico,
            "unidades": [],
        })
        item["unidades"].append(unidade_id)
    from app.workflow import registros_do_item
    for item in objetos_por_id.values():
        item['registros']=[dict(id=r.id,codigo=r.codigo_lgpd,contexto=r.contexto_atuacao_id,unidade=u)
                          for u in item['unidades'] for r in registros_do_item(sessao,item['id'],u)]
    objetos = list(objetos_por_id.values())
    ids_objetos = set(objetos_por_id)
    linhas_canais = sessao.execute(
        select(ObjetoCanal, Canal)
        .join(Canal, Canal.id == ObjetoCanal.canal_id)
        .where(
            ObjetoCanal.objeto_id.in_(ids_objetos),
            ObjetoCanal.vigente_de <= func.now(),
            or_(ObjetoCanal.vigente_ate.is_(None), ObjetoCanal.vigente_ate > func.now()),
            Canal.ativo.is_(True),
        )
        .order_by(ObjetoCanal.objeto_id, Canal.nome_canonico)
    ).all() if ids_objetos else []
    for vinculo, canal in linhas_canais:
        objetos_por_id[vinculo.objeto_id].setdefault("canais", []).append({
            "id": canal.id,
            "nome": canal.nome_canonico,
        })
    for objeto in objetos:
        objeto.setdefault("canais", [])
    objetos_sugeridos_por_canal = {}
    for vinculo, canal in linhas_canais:
        objetos_sugeridos_por_canal.setdefault(canal.id, []).append(vinculo.objeto_id)
    canais_catalogo = [
        {
            "id": canal.id,
            "nome": canal.nome_canonico,
            "objetos_sugeridos": objetos_sugeridos_por_canal.get(canal.id, []),
        }
        for canal in sessao.scalars(
            select(Canal).where(Canal.ativo.is_(True)).order_by(Canal.nome_canonico)
        )
    ]
    linhas_contextos = sessao.execute(
        select(ContextoAtuacao, ObjetoContextoCatalogo.objeto_id)
        .join(ObjetoContextoCatalogo,
              ObjetoContextoCatalogo.contexto_id == ContextoAtuacao.id)
        .where(
            ContextoAtuacao.ativo.is_(True),
            ObjetoContextoCatalogo.objeto_id.in_(ids_objetos),
            ObjetoContextoCatalogo.vigente_ate.is_(None),
        )
        .order_by(ContextoAtuacao.nome)
    ).all() if ids_objetos else []
    contextos_por_id = {}
    for contexto, objeto_id in linhas_contextos:
        item = contextos_por_id.setdefault(contexto.id, {
            "id": contexto.id,
            "nome": contexto.nome,
            "descricao": contexto.descricao,
            "objetos": [],
        })
        item["objetos"].append(objeto_id)
    contextos = list(contextos_por_id.values())
    return {
        "identidade": identidade,
        "unidades": unidades,
        "objetos": objetos,
        "contextos": contextos,
        "canais_catalogo": canais_catalogo,
    }


def carregar_registro(sessao, conta_id, registro_id):
    identidade = _identidade(sessao, conta_id)
    if identidade is None:
        return None, None
    registro = sessao.get(Registro, registro_id)
    if registro is None:
        return identidade, None
    if registro.id not in _ids_visiveis(sessao, identidade):
        return identidade, False
    unidade = sessao.get(Unidade, registro.unidade_principal_atual_id)
    resumo = _resumo_registro(registro, unidade, sessao)
    contexto = sessao.get(ContextoAtuacao, registro.contexto_atuacao_id)
    resumo["contexto_nome"] = None if contexto is None else contexto.nome
    confirmacao_canais = sessao.get(ConfirmacaoCanaisRegistro, registro.id)
    canais_registro = sessao.scalars(
        select(RegistroCanal)
        .where(RegistroCanal.registro_id == registro.id)
        .order_by(RegistroCanal.canal_nome_snapshot)
    ).all() if confirmacao_canais is not None else []
    confirmador_canais = (
        None if confirmacao_canais is None
        else sessao.get(Pessoa, confirmacao_canais.confirmado_por_id)
    )
    resumo["confirmacao_canais"] = (
        None if confirmacao_canais is None else {
            "objeto_id": confirmacao_canais.objeto_id,
            "situacao": confirmacao_canais.situacao,
            "versao_contrato_g1": confirmacao_canais.versao_contrato_g1,
            "confirmado_por_id": confirmacao_canais.confirmado_por_id,
            "confirmado_em": confirmacao_canais.confirmado_em,
            "confirmado_por_nome": (
                rotulo_interface(confirmador_canais.nome)
                if confirmador_canais is not None
                else confirmacao_canais.confirmado_por_id
            ),
            "canais": [
                {
                    "id": item.canal_id_snapshot,
                    "nome": item.canal_nome_snapshot,
                    "origem": item.origem_confirmacao,
                }
                for item in canais_registro
            ],
        }
    )
    instrumento = sessao.scalars(
        select(Instrumento).where(
            Instrumento.registro_id == registro.id,
            Instrumento.tipo_instrumento == "FORM1",
        )
    ).one()
    rascunho = sessao.get(RascunhoInstrumento, instrumento.id)
    autor_salvamento = None
    if rascunho is not None:
        pessoa = sessao.get(Pessoa, rascunho.salvo_por)
        autor_salvamento = rotulo_interface(pessoa.nome) if pessoa is not None else rascunho.salvo_por
    pode_preencher = any(
        item["unidade_id"] == registro.unidade_principal_atual_id
        and item["papel"] == "preenchedor"
        for item in identidade["designacoes"]
    )
    exercicio_apa = apa_em_exercicio(sessao, registro.unidade_principal_atual_id)
    pode_atribuir_arp = bool(
        exercicio_apa is not None
        and exercicio_apa["pessoa_id"] == identidade["pessoa_id"]
    )
    apa_abertura = sessao.get(Pessoa, registro.criado_por)
    apa_atual = (
        None if exercicio_apa is None
        else sessao.get(Pessoa, exercicio_apa["pessoa_id"])
    )
    atribuicao_integral = sessao.get(AtribuicaoForm1Integral, registro.id)
    arp_atual = (None if atribuicao_integral is None
                 else sessao.get(Pessoa, atribuicao_integral.arp_atual_id))
    rascunho_integral = sessao.get(RascunhoForm1Integral, registro.id)
    autor_integral = None
    if rascunho_integral is not None:
        pessoa = sessao.get(Pessoa, rascunho_integral.salvo_por)
        autor_integral = rotulo_interface(pessoa.nome) if pessoa is not None else rascunho_integral.salvo_por
    resposta_legada_2_1 = (
        None if rascunho_integral is None
        else rascunho_integral.conteudo.get("respostas", {}).get("2.1")
    )
    if confirmacao_canais is None:
        leitura_2_1 = {
            "estado": "sem_confirmacao_historica",
            "somente_leitura": False,
            "canais": [],
            "resposta_legada": resposta_legada_2_1,
            "confirmado_por": None,
            "confirmado_em": None,
        }
    else:
        leitura_2_1 = {
            "estado": {
                "identificados": "canais_confirmados",
                "nenhum": "ausencia_confirmada",
                "informacao_insuficiente": "confirmacao_pendente",
            }[confirmacao_canais.situacao],
            "somente_leitura": True,
            "canais": [
                {"id": item.canal_id_snapshot, "nome": item.canal_nome_snapshot}
                for item in canais_registro
            ],
            "resposta_legada": resposta_legada_2_1,
            "confirmado_por": resumo["confirmacao_canais"]["confirmado_por_nome"],
            "confirmado_em": confirmacao_canais.confirmado_em,
        }
    pode_editar_integral = _pode_editar_form1_integral(
        identidade, atribuicao_integral, registro
    )
    conteudo_integral = rascunho_integral.conteudo if rascunho_integral is not None else {}
    aviso_estrutura = None
    try:
        catalogo_integral = catalogo_efetivo(conteudo_integral)
        estrutura_integral = versao_estrutura(conteudo_integral)
    except ValueError:
        # Consulta não reinterpreta nem regrava uma estrutura histórica divergente.
        catalogo_integral = {}
        estrutura_integral = "Versão anterior"
        aviso_estrutura = "Este Registro foi gravado com uma versão anterior do FORM 1. As respostas continuam guardadas."
    condicoes_bloco12 = condicoes_guarda(conteudo_integral)
    operacoes_guarda = definicao_guarda()["operacoes"] if usa_guarda(conteudo_integral) else []
    ids_operacoes_guarda = {op[chave] for op in operacoes_guarda
                           for chave in ("procedimento", "evidencia", "localizacao")}

    alternativas_outro = alternativas_outro_por_campo()
    secretarias_integral = sessao.scalars(
        select(Unidade).where(
            Unidade.ativa.is_(True), Unidade.id != "UNID-GOV"
        ).order_by(Unidade.nome)
    ).all()

    secoes_cartilha = secoes_cartilha_disponiveis()

    def metadado_integral(campo_id):
        campo = catalogo_integral[campo_id]
        alternativas = campo.alternativas
        if campo_id in {"2.2", "2.4.1"}:
            alternativas = tuple((item.id, item.nome) for item in secretarias_integral)
        elif campo_id in {"2.8", "2.9", "2.10"}:
            alternativas = tuple((item, item) for item in FAIXAS_VOLUME_REV13)
        elif campo_id in {"4.2.5.1", "6.2.2", "9.2.2", "10.4"}:
            alternativas = tuple(
                (item, item) for item in catalogo_integral["5.1"].alternativas
            )
        else:
            alternativas = tuple((item, item) for item in alternativas)
        if campo_id == '9.1':
            alternativas = tuple((valor, rotulo.replace('AGENTE PÚBLICO AUTORIZADO', 'Servidor com acesso autorizado')) for valor, rotulo in alternativas)
        condicao = (
            CONDICOES_BLOCO_2.get(campo_id)
            or CONDICOES_BLOCO_4.get(campo_id)
            or CONDICOES_BLOCO_6.get(campo_id)
            or CONDICOES_BLOCO_8.get(campo_id)
            or CONDICOES_BLOCO_9.get(campo_id)
            or CONDICOES_BLOCO_10.get(campo_id)
            or CONDICOES_BLOCO_11.get(campo_id)
            or condicoes_bloco12.get(campo_id)
            or CONDICOES_BLOCO_14.get(campo_id)
        )
        condicoes = () if not condicao else (
            (condicao,) if isinstance(condicao[0], str) else condicao
        )
        usa_catalogo_5_1 = campo_id == "5.1" or campo_id in {
            "4.2.5.1", "6.2.2", "9.2.2", "10.4"
        }
        perguntas_interface = {
            "6.1.1": "Qual é a origem dos dados pessoais utilizados neste fluxo?",
            "10.1": "Neste serviço, processo ou atividade, os dados pessoais são enviados ou disponibilizados para acesso de outra unidade, Secretaria, órgão ou entidade, dentro ou fora da Prefeitura?",
        }
        ajudas_contextuais = {
            "9.1": "A autorização para acessar os dados não atribui o papel institucional de APA, responsável pela governança do Registro LGPD.",
            "10.1": "Considere tanto o envio de documentos ou arquivos quanto o acesso a informações por meio de sistemas. Inclua outras unidades da mesma Secretaria, outras Secretarias e entidades externas. Não confunda a circulação dos dados pessoais com a tramitação administrativa do Registro LGPD.",
            "2.8": "Atendimentos: quantidade de atendimentos realizados em um período.",
            "2.9": "Registros: estoque de registros administrativos existente em uma data de referência.",
            "2.10": "Ocorrências: eventos que geram atuações, em determinado período.",
            "6.1.1": (
                "Informe a categoria de quem fornece os dados ou identifique a unidade, "
                "órgão, entidade, sistema ou base de origem. Não registre nomes, CPF ou "
                "identificadores de cidadãos."
            ),
        }
        return {
            "id": campo.id,
            "pergunta": perguntas_interface.get(campo_id, campo.pergunta),
            "controle": campo.controle,
            "alternativas": alternativas,
            "instrucao": '' if campo_id == '10.2.1' else instrucao_para_interface(campo),
            "ajuda_contextual": ajudas_contextuais.get(campo_id),
            "ajuda_alternativas": AJUDAS_ALTERNATIVAS_FORM1.get(campo_id),
            "ajuda_cartilha": (
                None
                if campo_id not in AJUDAS_CARTILHA_FORM1
                else {
                    **AJUDAS_CARTILHA_FORM1[campo_id],
                    "versao": VERSAO_CARTILHA_AJUDAS_FORM1,
                    "disponivel": AJUDAS_CARTILHA_FORM1[campo_id]["secao_id"] in secoes_cartilha,
                }
            ),
            "alternativa_outro": alternativas_outro.get(campo_id),
            "classificacoes_dados": (
                CLASSIFICACOES_CATALOGO_5_1 if usa_catalogo_5_1 else {}
            ),
            "versao_classificacao_dados": (
                VERSAO_CLASSIFICACAO_CATALOGO_5_1 if usa_catalogo_5_1 else None
            ),
            "condicao": condicao if condicao and isinstance(condicao[0], str) else None,
            "condicoes": condicoes,
            "condicao_canal_ativa": (
                None
                if confirmacao_canais is None
                or confirmacao_canais.situacao == "informacao_insuficiente"
                or campo_id not in CONDICOES_CANAIS_BLOCO_2
                else CONDICOES_CANAIS_BLOCO_2[campo_id] in {
                    item.classificacao_form1_snapshot for item in canais_registro
                }
            ),
            "estrutura_destinatarios": campo_id == "10.2.1",
            "operacao_guarda": campo_id in ids_operacoes_guarda,
            "limite_texto": next((item.get("limite") for item in definicao_guarda()["campos"]
                                   if item["id"] == campo_id), None) if usa_guarda(conteudo_integral) else None,
            "categorias_municipais_destinatarios": sorted(CATEGORIAS_MUNICIPAIS_10_2) if campo_id == '10.2.1' else [],
            "obrigatoriedade": metadado_visual_obrigatoriedade(campo_id, conteudo_integral),
        }
    # Projeção de consulta: usa as mesmas condições e o mesmo catálogo da edição.
    # Não cria controles desabilitados nem altera o rascunho persistido.
    campos_leitura = {bloco: [] for bloco in range(1, 15)}
    if rascunho_integral is not None and not pode_editar_integral and "revisao_22" not in conteudo_integral:
        conteudo_leitura = rascunho_integral.conteudo
        respostas_leitura = conteudo_leitura.get("respostas", {})

        def leitura_do_campo(campo, respostas, complementos):
            condicoes = campo["condicoes"]
            especial = (CONDICOES_BLOCO_1.get(campo["id"])
                        or CONDICOES_PARTICIPANTE_BLOCO_3.get(campo["id"]))
            if especial:
                condicoes = (especial,)
            ativo = campo["condicao_canal_ativa"]
            if ativo is None:
                ativo = all(
                    any(valor in aceitos for valor in (
                        respostas.get(dependencia, []) if isinstance(respostas.get(dependencia), list)
                        else [respostas.get(dependencia)]
                    )) for dependencia, aceitos in condicoes
                )
            valor = respostas.get(campo["id"])
            return {"ativa": ativo, "valores": valor if isinstance(valor, list) else [valor] if valor else [],
                    "complemento": complementos.get(campo["id"])}

        for campo_id in catalogo_integral:
            bloco = 2 if campo_id in IDS_BLOCO_2 else int(campo_id.split(".")[0])
            if not bloco or campo_id == "2.1":
                continue  # A identidade e o retrato histórico de canais já têm componentes próprios.
            campo = metadado_integral(campo_id)
            if campo_id in IDS_PARTICIPANTE_BLOCO_3:
                leituras = [
                    {**leitura_do_campo(campo, item.get("respostas", {}), item.get("complementos", {})),
                     "participante": indice}
                    for indice, item in enumerate(conteudo_leitura.get("participantes", []), start=1)
                ] if respostas_leitura.get("3.1") == "Sim" else []
                campo["participantes_ativos"] = respostas_leitura.get("3.1") == "Sim"
            else:
                leituras = [leitura_do_campo(campo, respostas_leitura, conteudo_leitura.get("complementos", {}))]
            campos_leitura[bloco].append({**campo, "leituras": leituras})

    candidatos_arp = sessao.scalars(
        select(Pessoa)
        .join(Designacao, Designacao.pessoa_id == Pessoa.id)
        .where(
            Pessoa.ativa.is_(True),
            Pessoa.id != identidade["pessoa_id"],
            Designacao.unidade_id == registro.unidade_principal_atual_id,
            Designacao.papel == "preenchedor",
            Designacao.ativa.is_(True),
            Pessoa.contas.any(Conta.ativa.is_(True)),
        )
        .order_by(Pessoa.nome)
    ).unique().all()
    pre_validacao_integral = None if aviso_estrutura else _pre_validar_rascunho_integral(
        rascunho_integral,
        arp_atual=arp_atual,
        confirmacao_canais=confirmacao_canais,
        canais_registro=canais_registro,
    )
    painel_progresso_integral = (
        None if pre_validacao_integral is None else
        _projetar_painel_progresso_form1_integral(
            sessao, registro.id, pre_validacao_integral, rascunho_integral.conteudo
        )
    )
    conferencia_integral = sessao.get(ConferenciaInternaForm1Integral, registro.id)
    conferente = conferente_da_apresentacao(sessao, registro, conferencia_integral)
    devolucao_integral = _devolucao_para_interface(sessao, registro.id)
    confirmacao_integral = _confirmacao_para_interface(sessao, registro.id)
    historicos_conferencia = sessao.scalars(
        select(HistoricoConferenciaForm1Integral)
        .where(HistoricoConferenciaForm1Integral.registro_id == registro.id)
        .order_by(HistoricoConferenciaForm1Integral.numero_apresentacao)
    ).all()
    snapshots_historico = {
        item.snapshot_id: sessao.get(VersaoForm1Integral, item.snapshot_id)
        for item in historicos_conferencia
    }
    snapshot_conferencia = (
        None if conferencia_integral is None
        else sessao.get(VersaoForm1Integral, conferencia_integral.snapshot_id)
    )
    solicitante_conferencia = (
        None if conferencia_integral is None
        else sessao.get(Pessoa, conferencia_integral.solicitada_por_id)
    )
    from app.historico_importacao import correcoes_importacao
    resumo["form1_integral"] = {
        "correcoes_importacao": correcoes_importacao(sessao, registro.id),
        "fluxo_conferencia": projetar_fluxo_conferencia(sessao, registro.id, registro.unidade_principal_atual_id),
        "situacao": "rascunho" if rascunho_integral is not None else "nao_iniciado",
        "pode_atribuir_arp": pode_atribuir_arp,
        "pode_editar": pode_editar_integral,
        "campos_leitura": campos_leitura,
        "apa_abertura": None if apa_abertura is None else {
            "id": apa_abertura.id,
            "matricula": apa_abertura.matricula,
            "nome": rotulo_interface(apa_abertura.nome),
        },
        "apa_atual": None if apa_atual is None else {
            "id": apa_atual.id,
            "matricula": apa_atual.matricula,
            "nome": rotulo_interface(apa_atual.nome),
            "modalidade": exercicio_apa["modalidade"],
            "titular_id": exercicio_apa["titular_id"],
        },
        "arp_atual": None if arp_atual is None else {
            "id": arp_atual.id,
            "matricula": arp_atual.matricula,
            "nome": rotulo_interface(arp_atual.nome),
            "situacao": "vigente",
            "designado_em": atribuicao_integral.atribuido_em,
            "designado_por": atribuicao_integral.atribuido_por,
            "apa_tambem_arp": bool(
                apa_atual is not None and apa_atual.id == arp_atual.id
            ),
        },
        "versao_atribuicao": (0 if atribuicao_integral is None
                              else atribuicao_integral.versao),
        "candidatos_arp": [
            {"id": pessoa.id, "matricula": pessoa.matricula, "nome": rotulo_interface(pessoa.nome)}
            for pessoa in candidatos_arp
        ],
        "rascunho": None if rascunho_integral is None else {
            "conteudo": rascunho_integral.conteudo,
            "respostas": rascunho_integral.conteudo.get("respostas", {}),
            "participantes": rascunho_integral.conteudo.get("participantes", []),
            "destinatarios_10_2_1": rascunho_integral.conteudo.get("destinatarios_10_2_1", []),
            "destinatario_legado_10_2_1": rascunho_integral.conteudo.get("respostas", {}).get("10.2.1"),
            "versao": rascunho_integral.versao_rascunho,
            "salvo_por": autor_integral,
            "salvo_em": rascunho_integral.salvo_em,
        },
        "pre_validacao": pre_validacao_integral,
        "aviso_estrutura": aviso_estrutura,
        "perguntas_localizacao": [] if aviso_estrutura else perguntas_para_localizacao(conteudo_integral),
        "versao_estrutura": estrutura_integral,
        "titulo_bloco_14": TITULO_BLOCO_14 if "revisao_18" in conteudo_integral else "Achados e pendências",
        "extensao_medidas": conteudo_integral.get("extensao_medidas"),
        "extensao_guarda": conteudo_integral.get("extensao_guarda"),
        "operacoes_guarda": operacoes_guarda,
        "conferencia_interna": (
            None if conferencia_integral is None else {
                "situacao": conferencia_integral.situacao,
                "snapshot_id": conferencia_integral.snapshot_id,
                "rotulo_apresentacao": rotulo_apresentacao(snapshot_conferencia),
                "numero_snapshot": snapshot_conferencia.numero,
                "versao_rascunho": conferencia_integral.versao_rascunho,
                "solicitada_em": conferencia_integral.solicitada_em,
                "solicitada_por": (
                    conferencia_integral.solicitada_por_id
                    if solicitante_conferencia is None else
                    f"{solicitante_conferencia.matricula} — {rotulo_interface(solicitante_conferencia.nome)}"
                ),
                "pode_consultar": bool(
                    conferente == identidade["pessoa_id"]
                ),
            }
        ),
        "devolucao_interna": devolucao_integral,
        "confirmacao_interna": confirmacao_integral,
        "historico_conferencias": [
            {
                "rotulo_apresentacao": rotulo_apresentacao(item),
                "numero_apresentacao": item.numero_apresentacao,
                "versao_rascunho": item.versao_rascunho,
                "numero_snapshot": (
                    snapshots_historico[item.snapshot_id].numero
                    if snapshots_historico[item.snapshot_id] is not None
                    else item.snapshot_id
                ),
                "situacao": (
                    "Aguardando conferência do APA"
                    if item.situacao == "aguardando_conferencia_interna_apa"
                    else "Devolvida para ajustes"
                    if item.situacao == "devolvida_para_ajustes"
                    else "Conferência interna confirmada"
                ),
                "devolucao_anterior": historicos_conferencia[indice-1].devolvida_em if indice else None,
                "solicitada_em": item.solicitada_em,
                "devolvida_em": item.devolvida_em,
                "confirmada_em": item.confirmada_em,
                "justificativa_devolucao": item.justificativa_devolucao,
                "confirmada_por": (
                    None
                    if item.confirmada_por_id is None
                    else (
                        item.confirmada_por_id
                        if sessao.get(Pessoa, item.confirmada_por_id) is None
                        else (
                            f"{sessao.get(Pessoa, item.confirmada_por_id).matricula} · "
                            f"{rotulo_interface(sessao.get(Pessoa, item.confirmada_por_id).nome)}"
                        )
                    )
                ),
            }
            for indice, item in enumerate(historicos_conferencia)
        ],
        "aviso_apresentacao": aviso_apresentacao(rascunho_integral.conteudo) if rascunho_integral else "",
        "pode_solicitar_conferencia": bool(
            atividade_form1(sessao,registro_id)["iniciado"] and pode_editar_integral and rascunho_integral is not None
            and conferencia_integral is None
            and confirmacao_integral is None
            and (
                devolucao_integral is None
                or rascunho_integral.versao_rascunho
                > devolucao_integral["versao_rascunho"]
            )
        ),
        "painel_progresso": painel_progresso_integral,
        "proxima_providencia": _projetar_proxima_providencia_form1_integral(
            identidade=identidade,
            arp_atual=arp_atual,
            pode_editar=pode_editar_integral,
            rascunho=rascunho_integral,
            pre_validacao=pre_validacao_integral,
            papel_apa=("APA titular" if exercicio_apa and exercicio_apa["modalidade"] == "titular" else "APA suplente"),
            e_apa_atual=bool(
                exercicio_apa is not None
                and exercicio_apa["pessoa_id"] == identidade["pessoa_id"]
            ),
            conferencia_pendente=conferencia_integral is not None,
            pode_consultar_conferencia=bool(
                conferencia_integral is not None and conferente == identidade["pessoa_id"]
            ),
            devolucao=devolucao_integral,
            confirmacao=confirmacao_integral,
        ),
        "etapas": (
            {"numero": 1, "titulo": "Identificação e funcionamento do serviço", "blocos": "1 a 3"},
            {"numero": 2, "titulo": "Dados pessoais e operações de tratamento", "blocos": "4 a 8"},
            {"numero": 3, "titulo": "Acesso, compartilhamento e armazenamento", "blocos": "9 a 11"},
            {"numero": 4, "titulo": "Guarda, situações observadas e pendências", "blocos": "12 a 14"},
        ),
    }
    if "revisao_22" not in conteudo_integral and not aviso_estrutura:
        resumo["form1_integral"].update({
            "campos_bloco_1": {
                campo_id: {
                    "id": catalogo_integral[campo_id].id,
                    "pergunta": catalogo_integral[campo_id].pergunta,
                    "alternativas": catalogo_integral[campo_id].alternativas,
                    "instrucao": instrucao_para_interface(catalogo_integral[campo_id]),
                    "obrigatoriedade": metadado_visual_obrigatoriedade(campo_id, conteudo_integral),
                }
                for campo_id in ("1.1", "1.1.1", "1.2", "1.3", "1.4")
            },
            "campos_bloco_2": {
                campo_id: metadado_integral(campo_id) for campo_id in IDS_BLOCO_2
            },
            "leitura_2_1": leitura_2_1,
            "campo_3_1": metadado_integral("3.1"),
            "campos_participante": {
                campo_id: metadado_integral(campo_id)
                for campo_id in IDS_PARTICIPANTE_BLOCO_3
            },
            "campos_bloco_4": {
                campo_id: metadado_integral(campo_id) for campo_id in IDS_BLOCO_4
            },
            "campos_bloco_5": {
                campo_id: metadado_integral(campo_id) for campo_id in IDS_BLOCO_5
            },
            "campos_bloco_6": {
                campo_id: metadado_integral(campo_id) for campo_id in IDS_BLOCO_6
            },
            "campos_bloco_7": {
                campo_id: metadado_integral(campo_id) for campo_id in IDS_BLOCO_7
            },
            "campos_bloco_8": {
                campo_id: metadado_integral(campo_id) for campo_id in IDS_BLOCO_8
            },
            "campos_bloco_9": {
                campo_id: metadado_integral(campo_id) for campo_id in IDS_BLOCO_9
            },
            "campos_bloco_10": {
                campo_id: metadado_integral(campo_id) for campo_id in IDS_BLOCO_10
            },
            "unidades_destinatarios": [
                {"id": item.id, "nome": item.nome} for item in secretarias_integral
            ],
            "campos_bloco_11": {
                campo_id: metadado_integral(campo_id) for campo_id in catalogo_integral if campo_id.startswith("11.")
            },
            "campos_bloco_12": {
                campo_id: metadado_integral(campo_id) for campo_id in catalogo_integral if campo_id.startswith("12.")
            },
            "campos_bloco_13": {
                campo_id: metadado_integral(campo_id) for campo_id in catalogo_integral if campo_id.startswith("13.")
            },
            "campos_bloco_14": {
                campo_id: metadado_integral(campo_id) for campo_id in IDS_BLOCO_14
            },
        })
    resumo["form1"] = {
        "id": instrumento.id,
        "estado": instrumento.estado_instrumento,
        "estado_rotulo": ROTULOS_ESTADO_FORM1.get(
            instrumento.estado_instrumento, instrumento.estado_instrumento.replace("_", " ").capitalize()
        ),
        "pode_preencher": pode_preencher,
        "rascunho": None if rascunho is None else {
            "conteudo": rascunho.conteudo,
            "versao": rascunho.versao_rascunho,
            "salvo_por": autor_salvamento,
            "salvo_em": rascunho.salvo_em,
        },
        "catalogos": {
            "titulares": CATEGORIAS_TITULARES,
            "dados": CATEGORIAS_DADOS,
            "compartilhamentos": DESTINATARIOS_COMPARTILHAMENTO,
        },
    }
    from app.etapa_registro import etapa_atual
    resumo['etapa_atual'] = etapa_atual(sessao, registro, conta_id, resumo['form1_integral']['fluxo_conferencia'])
    from app.pontos_atencao_form1 import catalogo_nao_reconhecido, pontos_do_form1
    conteudo_pontos = rascunho_integral.conteudo if rascunho_integral else {}
    resumo['pontos_atencao'] = pontos_do_form1(conteudo_pontos)
    resumo['catalogo_pontos_nao_reconhecido'] = catalogo_nao_reconhecido(conteudo_pontos)
    return identidade, resumo


def papeis_em_sessao(sessao,conta_id, *, identidade=None):
    identidade=identidade or _identidade(sessao,conta_id,vinculos_vigentes=True)
    if not identidade:return 'Consulta'
    mapa={'responsavel_registro':'APA','preenchedor':'ARP','aal_form2':'AAL','gestor_fila':'gestor da fila','governanca_protecao_dados':'Encarregado de Dados (DPO)','juridico_form2':'Jurídico','curador':'Curador','demo34_gabinete':'Gabinete do Prefeito','demo34_secretario':'Secretário(a)','demo34_verificador':'Verificador do Comitê','demo34_relator':'Relator do Comitê'}
    papeis={mapa[d['papel']] for d in identidade['designacoes'] if d['papel'] in mapa}
    if sessao.scalar(select(AtribuicaoForm1Integral.registro_id).where(AtribuicaoForm1Integral.arp_atual_id==identidade['pessoa_id']).limit(1)):
        papeis.add('ARP')
    return ' · '.join(p for p in mapa.values() if p in papeis) or 'Consulta'


def cartao_reduzido_registro(sessao,conta_id,registro_id):
    # Contrato deliberadamente fechado: nenhuma resposta, documento ou anexo.
    identidade=_identidade(sessao,conta_id,vinculos_vigentes=True)
    registro=sessao.get(Registro,registro_id)
    if not identidade or not registro:return None
    contexto=sessao.get(ContextoAtuacao,registro.contexto_atuacao_id)
    fluxo=projetar_fluxo_conferencia(sessao,registro.id,registro.unidade_principal_atual_id)
    from app.etapa_registro import etapa_atual
    etapa=etapa_atual(sessao,registro,conta_id,fluxo)
    return dict(codigo=registro.codigo_lgpd,titulo=registro.titulo_objeto,
                contexto=contexto.nome if contexto else 'Contexto cadastrado',
                etapa=f"FORM {etapa['form']} — {etapa['situacao']}" if etapa['form']!='Ciclo completo' else 'Ciclo completo',apa=fluxo['apa'])
