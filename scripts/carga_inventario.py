"""Carga autorizada, transacional, com plano e identidades exclusivamente externos.

Não possui dados embutidos nem cria bancos. A preparação de esquema é explícita.
Não apresenta, confirma ou encaminha instrumentos. Contas terminam desativadas, salvo acesso demonstrativo explicitamente solicitado.
"""
import argparse
from datetime import datetime, timezone
import json
import re
from pathlib import Path
import sys
from uuid import uuid4

RAIZ = Path(__file__).resolve().parents[1]
if str(RAIZ) not in sys.path:
    sys.path.insert(0, str(RAIZ))

ALVO = 'lgpd_demo_1512'
TESTE = 'lgpd_lote20_carga_teste'
ORIGEM = 'importação autorizada da planilha do Inventário de Dados'


def ler_restrito(caminho):
    caminho = Path(caminho).resolve()
    if caminho == RAIZ or RAIZ in caminho.parents:
        raise ValueError('Plano e identidades devem permanecer fora do repositório.')
    return json.loads(caminho.read_text(encoding='utf-8-sig'))


def validar_destino(motor, *, teste=False):
    esperado = TESTE if teste else ALVO
    if motor.dialect.name != 'postgresql' or motor.url.database != esperado:
        raise ValueError('Destino diferente da base nominal autorizada.')


def validar_plano(plano, autores):
    casos = plano.get('casos', [])
    if [c['numero'] for c in casos] != list(range(1, 12)):
        raise ValueError('O plano deve ter exatamente onze casos, na ordem aprovada.')
    if set(autores) != {'autores'}:
        raise ValueError('Arquivo de autoria fora do formato permitido.')
    pessoas = {}
    for p in autores['autores']:
        if set(p) != {'chave', 'nome', 'matricula'}:
            raise ValueError('Autoria aceita somente chave, nome e matrícula; nenhum CPF ou senha.')
        if any(not isinstance(p[k], str) or not p[k].strip() for k in p):
            raise ValueError('Há autoria ou matrícula ainda não informada.')
        if len(p['nome']) > 100 or len(p['matricula']) > 30 or len(p['chave']) > 30:
            raise ValueError('Identificação excede os limites do cadastro.')
        if p['chave'] in pessoas:
            raise ValueError('Chave de autor repetida.')
        pessoas[p['chave']] = p
    if len({p['matricula'] for p in pessoas.values()}) != len(pessoas):
        raise ValueError('Matrícula repetida entre autores; unifique a identidade antes da carga.')
    usados = {c['autor'] for c in casos}
    if usados != set(pessoas):
        raise ValueError('Autores ausentes ou excedentes no arquivo restrito.')
    por_unidade = {}
    proibidas = re.compile(r'(?i)\((?:Ailton|TI|Fiscalização),|esclarecimento\s+\d|\?\s*confirmar|é de propósito|anotar em F1-')
    for c in casos:
        anterior = por_unidade.setdefault(c['unidade']['id'], c['autor'])
        if anterior != c['autor']:
            raise ValueError('Mais de um APA na mesma Secretaria exige decisão antes da carga.')
        if c['tipo'] not in ('servico', 'processo', 'atividade'):
            raise ValueError('Tipo de objeto inválido.')
        if 'rascunho' in c['contexto']['descricao'].casefold():
            raise ValueError('A marca de rascunho não entra no contexto da tela.')
        tela = json.dumps({k: c[k] for k in ('respostas', 'complementos', 'conjuntos', 'contexto')}, ensure_ascii=False)
        if proibidas.search(tela):
            raise ValueError('Nota interna identificada nos dados de tela.')
        if c['numero'] == 10:
            keys = set(c['respostas']) | set(c['complementos'])
            if any(re.match(r'^(?:[7-9]|1[0-4])\.', k) for k in keys) or c['conjuntos'].get('10'):
                raise ValueError('Caso 10 deve manter os blocos 7 a 14 vazios.')
    return pessoas


def conferir_vazia(sessao):
    from sqlalchemy import func, select, text
    from app.modelos import Registro, Conta, Pessoa
    from scripts.preparar_inventario import exigir_destino_vazio
    # O bloqueio dura até o fim da transação; um concorrente não passa entre
    # a verificação e a criação da primeira conta/Registro.
    sessao.execute(text('LOCK TABLE registro, conta, pessoa IN ACCESS EXCLUSIVE MODE'))
    exigir_destino_vazio(sessao.scalar(select(func.count()).select_from(Registro)),
                        sessao.scalar(select(func.count()).select_from(Conta)))
    if sessao.scalar(select(func.count()).select_from(Pessoa)):
        raise ValueError('Destino contém pessoas preexistentes; carga recusada.')


def instalar_esquema(motor, *, teste=False):
    """Exceção nominal somente para as duas bases do Lote 20; nada automático."""
    validar_destino(motor, teste=teste)
    from sqlalchemy import inspect, select, text
    from sqlalchemy.orm import Session
    from app.modelos import Base, VersaoEsquema, ReferenciaRestritaForms34
    from migracoes.aplicar import MIGRACOES
    from migracoes.fila_form2 import aplicar as fila
    from migracoes.base_forms34 import _instalar
    from carga_ficticia.temas_form4 import semear
    existentes = inspect(motor).get_table_names()
    if existentes:
        with Session(motor) as s, s.begin():
            conferir_vazia(s)
        raise ValueError('Esquema já existe; preparação recusada para não alterar uma base existente.')
    Base.metadata.create_all(motor)
    with Session(motor) as s, s.begin():
        s.add(VersaoEsquema(numero=1,nome='esquema inicial',aplicada_por='preparador_lote20'))
    for numero,nome,funcao in MIGRACOES:
        with Session(motor) as s, s.begin():
            funcao(s)
            s.add(VersaoEsquema(numero=numero,nome=nome,aplicada_por='preparador_lote20'))
    with Session(motor) as s, s.begin():
        fila(s)
    # Reutiliza a instalação explícita depois de validar o nome exato acima.
    # Não muda as recusas das migrações usadas pelas outras bases.
    _instalar(motor)
    with motor.begin() as c:
        ReferenciaRestritaForms34.__table__.create(c, checkfirst=True)
        c.execute(text('''CREATE OR REPLACE TRIGGER proteger_referencia_restrita34
            BEFORE UPDATE OR DELETE ON referencia_restrita_forms34
            FOR EACH ROW EXECUTE FUNCTION proteger_base_forms34()'''))
        with Session(bind=c) as s:
            semear(s)
            s.flush()
    with Session(motor) as s, s.begin():
        conferir_vazia(s)
    return len(inspect(motor).get_table_names())


def _permitido(resultado):
    if not resultado.get('permitido'):
        raise ValueError('Fluxo do domínio recusou a carga: ' + str(resultado.get('motivo', 'sem motivo')))
    return resultado


def carregar(motor, plano, autores, *, teste=False, falhar_apos=None, acesso_demonstrativo=False):
    validar_destino(motor, teste=teste)
    pessoas = validar_plano(plano, autores)
    if falhar_apos is not None and not teste:
        raise ValueError('Injeção de falha permitida somente no teste descartável.')
    from sqlalchemy import select
    from sqlalchemy.orm import Session
    from app.modelos import (Pessoa, Conta, Unidade, Designacao, FamiliaContexto,
        ContextoAtuacao, ObjetoCatalogo, UnidadeObjetoCatalogo, ObjetoContextoCatalogo,
        RascunhoForm1Integral)
    from app.workflow import criar_registro
    from app.atribuicao_form1_integral import atribuir_arp_form1_integral
    from app.rascunho_form1_integral import iniciar_rascunho_form1_integral
    from app.rev22_form1 import adotar, salvar, definicoes
    from app.eventos import registrar_auditoria
    catalogo = definicoes()
    for caso in plano['casos']:
        for grupo in [caso]+[g for grupos in caso['conjuntos'].values() for g in grupos]:
            if not (set(grupo['respostas']) | set(grupo.get('complementos',{}))) <= set(catalogo):
                raise ValueError('Pergunta desconhecida no plano; não descartar silenciosamente.')
        if set(caso['conjuntos']) - {'3','10'}:
            raise ValueError('Conjunto fora dos blocos repetidos.')
        for bloco,grupos in caso['conjuntos'].items():
            for grupo in grupos:
                if any(catalogo[k]['block']!=int(bloco) for k in set(grupo['respostas'])|set(grupo.get('complementos',{}))):
                    raise ValueError('Pergunta fora do conjunto informado.')
    agora = datetime.now(timezone.utc)
    run = uuid4().hex
    resultados = []
    with Session(motor, expire_on_commit=False) as s, s.begin():
        conferir_vazia(s)
        unidades = {c['unidade']['id']:c['unidade']['nome'] for c in plano['casos']}
        for uid,nome in unidades.items():
            atual = s.get(Unidade,uid)
            if atual and atual.nome != nome:
                raise ValueError('Unidade do plano diverge do catálogo existente.')
            if not atual: s.add(Unidade(id=uid,nome=nome,ativa=True))
        s.add(FamiliaContexto(id='INV',nome='Inventário autorizado',mutuamente_exclusiva=False))
        s.flush()
        ids={}; contas={}
        for chave,p in pessoas.items():
            pid='PESSOA-INV-'+uuid4().hex[:20]
            cid=p['matricula'] if acesso_demonstrativo else 'CONTA-INV-'+uuid4().hex[:20]
            ids[chave]=pid; contas[chave]=cid
            s.add(Pessoa(id=pid,nome=p['nome'],matricula=p['matricula'],ativa=True))
            s.flush()
            s.add(Conta(id=cid,pessoa_id=pid,ativa=True))
        s.flush()
        designados=set()
        for caso in plano['casos']:
            uid=caso['unidade']['id']; autor=caso['autor']; n=caso['numero']; cid=contas[autor]
            if (autor,uid) not in designados:
                for papel in ('responsavel_registro','preenchedor'):
                    s.add(Designacao(pessoa_id=ids[autor],unidade_id=uid,papel=papel,ativa=True,
                        tipo_apa='titular' if papel=='responsavel_registro' else None,
                        vigente_de=agora,fundamento_administrativo=ORIGEM))
                designados.add((autor,uid))
            obj=f'OBJ-INV-{n:02d}'; ctx=f'CTX-INV-{n:02d}'
            s.add(ObjetoCatalogo(id=obj,tipo_objeto=caso['tipo'],nome_canonico=caso['nome'],ativo=True))
            s.add(ContextoAtuacao(id=ctx,familia_id='INV',nome=caso['contexto']['nome'],
                                 descricao=caso['contexto']['descricao'],ativo=True))
            s.flush()
            s.add(UnidadeObjetoCatalogo(unidade_id=uid,objeto_id=obj,papel='RESPONSAVEL',fonte=ORIGEM,vigente_de=agora))
            s.add(ObjetoContextoCatalogo(objeto_id=obj,contexto_id=ctx,fonte=ORIGEM,vigente_de=agora))
            s.flush()
            def comando(): return 'IMP-'+uuid4().hex
            criado=_permitido(criar_registro(s,comando_id=comando(),conta_id=cid,unidade_id=uid,
                contexto_id=ctx,titulo_objeto=caso['nome'],objeto_principal_id=obj,momento=agora))
            rid=criado['registro_id']
            _permitido(atribuir_arp_form1_integral(s,comando_id=comando(),conta_id=cid,registro_id=rid,modo='proprio',momento=agora))
            _permitido(iniciar_rascunho_form1_integral(s,comando_id=comando(),conta_id=cid,registro_id=rid,momento=agora))
            draft=s.get(RascunhoForm1Integral,rid)
            _permitido(adotar(s,comando_id=comando(),conta_id=cid,registro_id=rid,
                             versao_lida=draft.versao_rascunho,confirmar=True))
            # confirmar=True é só adoção técnica da estrutura REV22, não conferência do APA.
            for bloco in range(1,15):
                respostas={k:v for k,v in caso['respostas'].items() if k in catalogo and catalogo[k]['block']==bloco}
                extras={k:v for k,v in caso['complementos'].items() if k in catalogo and catalogo[k]['block']==bloco}
                if respostas or extras:
                    _permitido(salvar(s,comando_id=comando(),conta_id=cid,registro_id=rid,
                        versao_lida=draft.versao_rascunho,bloco=bloco,respostas=respostas,complementos=extras))
                for indice,grupo in enumerate(caso['conjuntos'].get(str(bloco),[]),1):
                    _permitido(salvar(s,comando_id=comando(),conta_id=cid,registro_id=rid,
                        versao_lida=draft.versao_rascunho,bloco=bloco,conjunto=indice,
                        respostas=grupo['respostas'],complementos=grupo.get('complementos',{})))
            # Não aceitar descarte silencioso de campo desconhecido/inativo.
            gravadas=draft.conteudo['respostas']
            if any(gravadas.get(k)!=v for k,v in caso['respostas'].items()):
                raise ValueError(f'Caso {n}: resposta não preservada pelo domínio; transação recusada.')
            if any(draft.conteudo.get('complementos',{}).get(k)!=v for k,v in caso['complementos'].items()):
                raise ValueError(f'Caso {n}: complemento não preservado pelo domínio.')
            for bloco,grupos in caso['conjuntos'].items():
                salvos=draft.conteudo.get('conjuntos_rev22',{}).get(bloco,[])
                if len(salvos)!=len(grupos):raise ValueError('Conjunto não preservado.')
                for entrada,gravado in zip(grupos,salvos):
                    if any(gravado.get('respostas',{}).get(k)!=v for k,v in entrada['respostas'].items()) or any(gravado.get('complementos',{}).get(k)!=v for k,v in entrada.get('complementos',{}).items()):
                        raise ValueError('Resposta do conjunto não preservada.')
            registrar_auditoria(s,'importacao_inventario_form1','sistema','importador_inventario',
                {'origem':ORIGEM,'registro_id':rid,'caso':n,'autor_fonte_id':ids[autor],
                 'execucao':run,'apresentado':False,'confirmado':False,
                 'acesso_demonstrativo_por_matricula':acesso_demonstrativo})
            resultados.append({'caso':n,'registro_id':rid,'codigo':criado['codigo_lgpd']})
            if falhar_apos == n: raise ValueError('Falha simulada para conferir rollback.')
        for conta in s.scalars(select(Conta).where(Conta.id.in_(contas.values()))):
            conta.ativa=bool(acesso_demonstrativo)
        s.flush()
    return resultados


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--plano',type=Path,required=True)
    parser.add_argument('--autores',type=Path,required=True)
    parser.add_argument('--executar',action='store_true',required=True)
    parser.add_argument('--teste',action='store_true')
    parser.add_argument('--acesso-demonstrativo',action='store_true',
                        help='Mantém contas ativas com matrícula como identificador, sem senha; somente demonstração autorizada.')
    args=parser.parse_args()
    plano=ler_restrito(args.plano); autores=ler_restrito(args.autores)
    validar_plano(plano,autores)  # matrículas ausentes recusadas antes de conectar
    from app.banco import motor
    resultado=carregar(motor,plano,autores,teste=args.teste,acesso_demonstrativo=args.acesso_demonstrativo)
    estado='ativas para demonstração' if args.acesso_demonstrativo else 'desativadas'
    print(f'{len(resultado)} Registros salvos. Contas {estado}. Nenhuma apresentação ou confirmação.')


if __name__=='__main__':
    try: main()
    except Exception:
        # Não imprimir SQL/parametrização, identidades ou credenciais no terminal.
        raise SystemExit('Carga recusada; nenhuma transação parcial confirmada. Confira a validação restrita.') from None
