"""Rascunho candidato versionado. Catálogo fornecido pela instalação privada."""
from app.alternativas_exclusivas import exclusiva
from copy import deepcopy
from hashlib import sha256
from pathlib import Path
from uuid import uuid4
import json
import re

VERSAO = 'F1-C3-REV22-CANDIDATA-v1'
LACRE = '26ca345a57a8c1eefadae871e004b750fe84a39dd71fdfdca79332be2fe82719'
LACRES_HISTORICOS = frozenset(('53cf2fa9527f33f07eb5ab5946f704735dea9599b861aa031d17d8f4af2da050','8494503ea339eb481e9d886f0d2c984f0cb7329cf5ea3877e35f73659c4670dd','358585c166cc435c581b6c0318d1a92851cf07547872f58d31ea0fa40dd09646','443eefd3df2d4491269c11b75b4f18059d41d4bd5ccc2fab88852c1f02ed2cde','05146522c241de2429975a406bb8173eb2f1a50a55f0f8027200db84abb74a09','dc3603e502255f0f7754a0321a4182cd80c004a97b714a53ba05a0ee6d85b6ad','1b3562e336717d0eac89f141c89377c359e9de5ae0d2fac81d73f79e2090fbb5','6caa5e834c7c7efccb6c4b95f31707c21ece966c8e872a5dc2bc35d49143dd23','064216ae5a32bb189caea3f125ad8405314cbca12eac72a3679995f00b48a9c3','49d70207702e3201b85f11cff44686d9f711310d4374c06842772094b98a92e8','03cf8b3dd6137c1748ed43438c6516f9972c1b7a723cc98ef672f651e112de47',))
NOVOS = ('2.1.1', '3.4.2', '4.1.1', '4.1.2', '12.1.4')
EQUIVALENCIA = dict(zip(('8.7','8.8','8.8.1','8.9'), ('WPP.1','WPP.2','WPP.3','WPP.4')))

# Contagem de preenchimento, não obrigatoriedade (decisão de 25/11).
EXCECOES_CONTAGEM = frozenset()
CAMPOS_ABERTURA = frozenset(('1.2',))  # C173: nome editável também integra a contagem.


def contagem_blocos(conteudo):
    defs = definicoes()
    gerais = conteudo.get('respostas', {})
    saida = {}
    for bloco in range(1, 15):
        n = m = 0
        for key, q in defs.items():
            if q['block'] != bloco or key in CAMPOS_ABERTURA | EXCECOES_CONTAGEM:
                continue
            if q.get('informativa') or q.get('excecao') or q['kind'] in ('readonly', 'calculated', 'info'):
                continue
            grupos = [gerais]
            if bloco in (3, 10) and key != f'{bloco}.1':
                grupos = [{**gerais, **r.get('respostas', {})} for r in conteudo.get('conjuntos_rev22', {}).get(str(bloco), [])] or [gerais]
            for respostas in grupos:
                if not ativa(key, respostas): continue
                m += 1
                valor = respostas.get(key)
                if isinstance(valor, str): valor = valor.strip()
                if valor not in (None, '', [], 'Sem resposta'): n += 1
        texto = 'Ainda não preenchido' if not n else '✓ Todas as perguntas respondidas' if n == m else f'◐ Em preenchimento · {n} de {m} perguntas respondidas'
        saida[bloco] = dict(respondidas=n, ativas=m, texto=texto)
    return saida


def condicoes_tela():
    """Dados da mesma política usada pelo servidor, sem enunciados no JavaScript."""
    return {k: dict(conditions=q['conditions'], block=q['block']) for k, q in definicoes().items()}


def orientacao_condicional(key):
    q=definicoes()[key]
    if key.startswith(('OUV.', 'ESIC.')):
        canal = 'Ouvidoria' if key.startswith('OUV.') else 'e-SIC'
        return f'Disponível quando {canal} for marcado em F1-2.1 ou F1-2.1.1.'
    if key.startswith('WPP.'):
        return 'Disponível quando WhatsApp for marcado em F1-8.3 ou nos canais informados no bloco 2.'
    conditions=q['conditions']
    if conditions and isinstance(conditions[0],str): conditions=[conditions]
    if conditions:
        return 'Disponível quando '+ ' e '.join('a resposta a F1-'+k+' for '+ ' ou '.join(choices) for k,choices in conditions)+'.'
    if key.startswith('3.') and key!='3.1':return 'Disponível quando a resposta a F1-3.1 for Sim.'
    if key.startswith('10.') and key!='10.1':return 'Disponível quando a resposta a F1-10.1 for Sim ou Em alguns casos.'
    return 'Disponível quando a pergunta de origem indicar uma situação aplicável.'

def grupos_condicionais(campos):
    """Uma orientação por condição; mantém os identificadores para atualização na tela."""
    grupos = {}
    import re
    presentes = {q['id'] for q in campos}
    for q in campos:
        texto = q['orientacao_condicional']
        condicao = texto.removeprefix('Disponível quando ').rstrip('.')
        if ' aparecem quando ' in condicao:
            condicao = condicao.split(' aparecem quando ',1)[1]
        elif ' aparecem se ' in condicao:
            condicao = condicao.split(' aparecem se ',1)[1]
        fontes = re.findall(r'F1-([\d.]+)', texto)
        apos = next((f.rstrip('.') for f in fontes if f.rstrip('.') in presentes), None)
        grupo = grupos.setdefault(texto, dict(ids=[], quantidade=0,
            condicao=condicao, apos=apos or (campos[0]['id'] if campos else None)))
        grupo['ids'].append(q['id'])
        grupo['quantidade'] += not q['ativa']
    return list(grupos.values())


def pendencias_automaticas(conteudo):
    """Lista de respostas ativas A confirmar; não cria pendências nem altera dados."""
    defs = definicoes()
    gerais = conteudo.get('respostas', {})
    grupos = [(gerais, None, None)]
    for bloco, conjuntos in conteudo.get('conjuntos_rev22', {}).items():
        grupos.extend(({**gerais, **c.get('respostas', {})}, int(bloco), n)
                      for n,c in enumerate(conjuntos,1))
    saida = []
    for respostas, bloco, conjunto in grupos:
        for key,valor in respostas.items():
            q=defs.get(key)
            if not q or (bloco is not None and (q['block'] != bloco or key == f'{bloco}.1')):continue
            if 'A confirmar' in (valor if isinstance(valor,list) else [valor]) and ativa(key,respostas):
                saida.append(dict(id=key,bloco=q['block'],conjunto=conjunto))
    return saida


def pre_validar(conteudo):
    """Consulta candidata; não presume uma nova matriz de obrigatoriedade."""
    avisos=[];respostas=conteudo.get('respostas',{})
    for k,q in definicoes().items():
        if q['block']==0:continue
        if ativa(k,respostas) and not respostas.get(k) and q['block'] not in (3,10):
            avisos.append({'campo_id':k,'bloco':str(q['block']),'tipo':'aviso','pergunta':q['question'],
                'detalhe':'Sem resposta no rascunho candidato. Não equivale a Não ou Não se aplica.'})
    pendentes=[{'tipo':'governanca','detalhe':'Matriz de obrigatoriedade REV22 e conclusão institucional pendentes de deliberação.'}]
    return dict(consultiva=True,submissao_habilitada=False,versao_politica='REV22-CANDIDATA',
        matriz_base='REV22-PENDENTE',versao_estrutura=VERSAO,matriz_extensao=None,matriz_guarda=None,
        incompletos=[],nao_aplicaveis=[],regras_pendentes=pendentes,avisos=avisos,por_bloco=[],
        quantidades={'avisos':len(avisos),'incompletos':0,'nao_aplicaveis':0,'regras_pendentes':1})

PASTA_CATALOGOS = Path(__file__).parent/'catalogos'


def definicoes(lacre=None):
    esperado = lacre or LACRE
    if esperado not in LACRES_HISTORICOS | {LACRE}:
        raise ValueError('Estrutura REV22 divergente.')
    nome = 'form1_rev22_privado.json' if esperado == LACRE else f'form1_rev22_{esperado}_privado.json'
    raw=(PASTA_CATALOGOS/nome).read_bytes()
    if sha256(raw).hexdigest()!=esperado: raise ValueError('Catálogo privado REV22 divergente.')
    return {q['id']:q for q in json.loads(raw)['items']}

def catalogo(lacre=None):
    from app.form1_integral import CampoForm1Integral
    tipos={'multi':'seleção múltipla (combo com marcações)', 'single':'seleção única (combo)', 'unit':'seleção única (combo)', 'text':'texto curto'}
    return {k:CampoForm1Integral(k, f"BLOCO {q['block']} — {q['title']}", q['question'],tipos[q['kind']],tuple(q['options']),q['help']) for k,q in definicoes(lacre).items()}

def blocos_com_respostas(conteudo):
    campos = definicoes()
    blocos = set()
    grupos = [conteudo]
    for conjuntos in conteudo.get("conjuntos_rev22", {}).values():
        grupos.extend(conjuntos)
    for grupo in grupos:
        for chave, valor in grupo.get("respostas", {}).items():
            if chave in campos and campos[chave]["block"] and valor not in (None, "", []):
                blocos.add(campos[chave]["block"])
    return blocos


def respostas_conjuntos(conteudo):
    defs=definicoes(conteudo.get("revisao_22", {}).get("catalogo_sha256"));itens=[]
    for bloco,rows in conteudo.get('conjuntos_rev22',{}).items():
        for indice,row in enumerate(rows,1):
            for k,v in row.get('respostas',{}).items():
                if k in defs:
                    itens.append({'id':k,'pergunta':defs[k]['question'], 'valor':deepcopy(v),
                        'complemento':row.get('complementos',{}).get(k),
                        'respondida':True,'conjunto':indice,'conjunto_id':row['id']})
    return itens

def ativa(key, respostas, *, catalogo=None):
    catalogo = definicoes() if catalogo is None else catalogo
    q = catalogo[key]
    def tem(k, choices):
        v=respostas.get(k,[]); v=v if isinstance(v,list) else [v]
        return any(x in choices for x in v)
    canais=[]
    for k in ('2.1','2.1.1','8.3'):
        v=respostas.get(k,[]);canais.extend(v if isinstance(v,list) else [v])
    if key.startswith('WPP.') and not any('WhatsApp' in x for x in canais if isinstance(x,str)):return False
    if key.startswith('OUV.') and 'Ouvidoria' not in canais:return False
    if key.startswith('ESIC.') and 'e-SIC' not in canais:return False
    if key.startswith('3.') and key!='3.1' and not tem('3.1',('Sim',)):return False
    if key.startswith('10.') and key!='10.1' and not tem('10.1',('Sim','Em alguns casos')):return False
    if key in ('13.3','13.4') and not any(x not in ('A confirmar','Não se aplica','Nenhuma das situações acima') for x in respostas.get('13.1',[])):return False
    conditions=q['conditions']
    if key.startswith(('OUV.','ESIC.')):
        conditions=[c for c in conditions if isinstance(c,(list,tuple)) and c[0]!='2.1'] if conditions and not isinstance(conditions[0],str) else []
    if conditions and isinstance(conditions[0],str):conditions=[conditions]
    return all(tem(k,choices) and (k==key or ativa(k,respostas,catalogo=catalogo)) for k,choices in conditions)

def validar(q,v):
    if v in (None,'',[]):return None
    if q['kind']=='multi':
        if not isinstance(v,list) or not all(isinstance(x,str) for x in v):raise ValueError('Seleção múltipla inválida.')
        if len(set(v))!=len(v) or not set(v)<=set(q['options']):raise ValueError('Alternativa desconhecida ou repetida.')
        if len(v)>1 and any(exclusiva(x) for x in v):raise ValueError('Alternativa exclusiva combinada com outra.')
    elif not isinstance(v,str) or '\x00' in v or len(v)>2000:raise ValueError('Texto inválido ou maior que 2.000 caracteres.')
    elif q['kind']=='single' and v not in q['options']:raise ValueError('Alternativa desconhecida.')
    if q['id']=='12.1.1' and not v.isdigit():raise ValueError('Informe apenas o número do prazo.')
    return v.strip() if isinstance(v,str) else v

def migrar(conteudo, catalogo_anterior):
    """Copia somente valores semanticamente compatíveis; nunca altera snapshot."""
    novo=deepcopy(conteudo); old=deepcopy(conteudo.get('respostas',{}));dest={};legado={};defs=definicoes()
    for key,value in old.items():
        target=EQUIVALENCIA.get(key,key)
        # 4.1 mudou de categorias compostas para papel. Bloco 10 agora é por destinatário.
        if target not in defs or key=='4.1' or (key.startswith('10.') and key!='10.1'):
            legado[key]=value;continue
        q=defs[target]
        anterior=catalogo_anterior.get(key)
        if anterior and q['kind'] in ('single','multi') and not set(anterior.alternativas)<=set(q['options']):
            legado[key]=value;continue
        try:dest[target]=validar(q,value)
        except (ValueError,TypeError):legado[key]=value
    for key in NOVOS:dest.pop(key,None)
    novo['respostas']={k:v for k,v in dest.items() if v is not None}
    novo['revisao_22']={'versao':VERSAO,'catalogo_sha256':LACRE,'legado':legado,
        'complementos_anteriores':deepcopy(conteudo.get('complementos',{})),
        'participantes_anteriores':deepcopy(conteudo.get('participantes',[])),
        'destinatarios_anteriores':deepcopy(conteudo.get('destinatarios_10_2_1',[])),
        'novos_sem_resposta':list(NOVOS),'equivalencia':EQUIVALENCIA}
    # Conjuntos antigos continuam no retrato anterior e no histórico da adoção.
    novo['participantes']=[];novo['destinatarios_10_2_1']=[];novo['complementos']={}
    novo['conjuntos_rev22']={'3':[],'10':[]}
    return novo

def _preparar(sessao, parametros, tipo):
    from app.rascunho_form1_integral import _preparar_alteracao,_negar,_lacre
    from app.modelos import ConferenciaInternaForm1Integral
    registro,pessoa,rascunho,cmd,resposta=_preparar_alteracao(sessao,comando_id=parametros['comando_id'],tipo_comando=tipo,conta_id=parametros['conta_id'],registro_id=parametros['registro_id'],versao_lida=parametros['versao_lida'],parametros=parametros)
    if resposta is not None:return registro,pessoa,rascunho,cmd,resposta
    if registro.estado_atual!='em_andamento' or sessao.get(ConferenciaInternaForm1Integral,registro.id) or _lacre(rascunho.conteudo)!=rascunho.lacre_conteudo:
        return registro,pessoa,rascunho,cmd,_negar(sessao,cmd,cmd.ator_tipo,cmd.ator_id,parametros['conta_id'],registro.id,tipo,'Rascunho indisponível, em conferência ou com integridade divergente.')
    return registro,pessoa,rascunho,cmd,None

def _gravar(sessao,registro,pessoa,r,cmd,params,novo,tipo,detalhes,ordem=1):
    from app.rascunho_form1_integral import _salvar_conteudo,_agora_utc
    from app.eventos import registrar_auditoria
    result=_salvar_conteudo(sessao,comando=cmd,registro=registro,rascunho=r,pessoa_id=pessoa,versao_lida=params['versao_lida'],conteudo=novo,tipo_evento=tipo,motivo='Rascunho candidato REV22 salvo.',detalhes={**detalhes,'conteudo_rev22':deepcopy(novo)},momento=_agora_utc(),ordem_no_comando=ordem)
    registrar_auditoria(sessao,tipo,cmd.ator_tipo,cmd.ator_id,{'registro_id':registro.id,**detalhes},comando_id=cmd.id)
    return result

def adotar(sessao, *, comando_id,conta_id,registro_id,versao_lida,confirmar):
    params=dict(comando_id=comando_id,conta_id=conta_id,registro_id=registro_id,versao_lida=versao_lida,confirmar=confirmar)
    reg,pessoa,r,cmd,res=_preparar(sessao,params,'adotar_rev22_form1')
    if res is not None:return res
    if confirmar is not True or 'revisao_22' in r.conteudo:raise ValueError('Confirme a adoção em um rascunho anterior à REV22.')
    from app.submissao_form1_integral import preparar_snapshot_na_transacao
    from app.extensao_medidas_form1 import catalogo_efetivo
    from app.rascunho_form1_integral import _agora_utc
    snap,ev=preparar_snapshot_na_transacao(sessao,comando=cmd,registro=reg,rascunho=r,pessoa_id=pessoa,momento=_agora_utc(),reusar_existente=True)
    novo=migrar(r.conteudo,catalogo_efetivo(r.conteudo))
    novo['revisao_22'].update(snapshot_anterior_id=snap.id,lacre_anterior=snap.lacre,adotada_por=pessoa)
    return _gravar(sessao,reg,pessoa,r,cmd,params,novo,'adotar_rev22_form1',{'snapshot_anterior_id':snap.id},2 if ev else 1)

def salvar(sessao, *, comando_id,conta_id,registro_id,versao_lida,bloco,respostas,conjunto=None,complementos=None):
    params=dict(comando_id=comando_id,conta_id=conta_id,registro_id=registro_id,versao_lida=versao_lida,bloco=bloco,respostas=respostas,conjunto=conjunto,complementos=complementos)
    reg,pessoa,r,cmd,res=_preparar(sessao,params,'salvar_bloco_rev22_form1')
    if res is not None:return res
    if 'revisao_22' not in r.conteudo or not 1<=bloco<=14:raise ValueError('Estrutura ou bloco incompatível.')
    defs=definicoes();novo=deepcopy(r.conteudo);valores=novo.setdefault('respostas',{})
    fields={k:q for k,q in defs.items() if q['block']==bloco}
    repetidos=bloco in (3,10) and conjunto is not None
    if repetidos:
        if not isinstance(conjunto,int) or not 1<=conjunto<=100:raise ValueError('Conjunto inválido.')
        rows=novo.setdefault('conjuntos_rev22',{}).setdefault(str(bloco),[])
        if conjunto>len(rows)+1:raise ValueError('Conjunto fora de sequência.')
        if conjunto==len(rows)+1:rows.append({'id':str(uuid4()),'respostas':{},'complementos':{}})
        target=rows[conjunto-1];values=target['respostas']
        if f'{bloco}.1' not in respostas:fields.pop(f'{bloco}.1',None)
    else:
        if bloco in (3,10):fields={f'{bloco}.1':fields[f'{bloco}.1']}
        target=novo;values=valores
    if not isinstance(respostas,dict) or not set(respostas)<=set(fields):raise ValueError('Campo fora do bloco.')
    validated={}
    for k,v in respostas.items():
        try: validated[k]=validar(fields[k],v)
        except ValueError as erro: raise ValueError(f'F1-{k}: {erro}') from erro
    merged={**valores,**values,**validated}
    for key,v in validated.items():
        if v is not None and not ativa(key,merged):raise ValueError(f'F1-{key}: salve a pergunta de origem antes de responder este campo.')
        if fields[key]['kind']=='unit' and v:
            from app.modelos import Unidade
            unit=sessao.get(Unidade,v)
            if not unit or not unit.ativa or unit.id=='UNID-GOV':raise ValueError('Unidade fora da tabela-mestre ativa.')
        destino=valores if repetidos and key==f'{bloco}.1' else values
        if v is None:destino.pop(key,None)
        else:destino[key]=v
    if valores.get('2.1') in valores.get('2.1.1',[]):raise ValueError('O canal principal não deve se repetir nos adicionais.')
    if valores.get('8.1') in ('Físico','Digital'):
        fisicos={'Processo administrativo físico','Arquivo físico da unidade'}
        chosen=valores.get('8.2',[])
        if any(v!='A confirmar' and ((v in fisicos)!=(valores['8.1']=='Físico')) for v in chosen):raise ValueError('Ambientes incompatíveis com o meio informado em F1-8.1.')
    extras=target.setdefault('complementos',{})
    for key,value in (complementos or {}).items():
        if key not in fields or not isinstance(value,str) or len(value)>1000 or '\x00' in value:raise ValueError('Complemento inválido.')
        if value.strip():extras[key]=value.strip()
        else:extras.pop(key,None)
    from app.opcao_outro import validar_outro, selecionou_outro
    # Complemento desmarcado não integra a resposta corrente, mesmo em POST forjado.
    for key,q in fields.items():
        if q['kind'] in ('single','multi') and not selecionou_outro(merged.get(key)):
            extras.pop(key,None)
    for key in set(validated)|set(complementos or {}):
        # Somente valores de alternativas conhecidas; texto livre nunca é alternativa.
        if fields[key]['kind'] in ('single','multi') and ativa(key,merged):
            validar_outro(merged.get(key),extras.get(key,''),'F1-'+key)
    # Respostas que saem de aplicabilidade ficam no histórico, sem reativação implícita.
    archive=novo.setdefault('inativas_rev22',[])
    groups=[(valores,novo.get('complementos',{}),None)]
    for b,rows in novo.get('conjuntos_rev22',{}).items():groups += [(row['respostas'],row.get('complementos',{}),row['id']) for row in rows]
    for answers,extras,cid in groups:
        context={**valores,**answers}
        for key in list(answers):
            if key in defs and not ativa(key,context):archive.append({'id':key,'valor':answers.pop(key),'complemento':extras.pop(key,None),'conjunto':cid,'versao':versao_lida+1})
    return _gravar(sessao,reg,pessoa,r,cmd,params,novo,'salvar_bloco_rev22_form1',{'bloco':bloco,'conjunto':conjunto})


def orientacao_sem_marcadores(texto):
    """A orientação é texto, não uma segunda representação de controles."""
    linhas=[]
    for linha in (texto or '').splitlines():
        if not any(m in linha for m in ('☐', '○')):
            linhas.append(linha)
            continue
        partes=[p.strip() for p in re.split('[☐○]', linha)]
        prefixo=partes[0]
        alternativas=[p for p in partes[1:] if p]
        lista=('; '.join(alternativas) if '☐' in linha else
               ', '.join(alternativas[:-1])+' ou '+alternativas[-1] if len(alternativas)>1 else ''.join(alternativas))
        linhas.append((prefixo+' ' if prefixo else 'Alternativas: ')+lista)
    return re.sub(r'\bSe\s+Sim:\s*$', '', '\n'.join(linhas), flags=re.I).rstrip()
