"""Atualização de carga com dados sintéticos; nunca conecta à vistoria."""
from copy import deepcopy
import pytest
from sqlalchemy import select,func
from sqlalchemy.orm import Session
from scripts.carga_inventario import carregar
from scripts.atualizar_inventario import atualizar, complementar_autorizacao
from app.modelos import RascunhoForm1Integral,Evento,Comando
from testes.test_lote20_carga import massa_sintetica,destino_vazio


def preparar(motor):
    plano,autores=massa_sintetica()
    regs=carregar(motor,plano,autores,teste=True)
    with Session(motor) as s:
        itens=[]
        for reg in regs[:2]:
            r=s.get(RascunhoForm1Integral,reg['registro_id'])
            itens.append(dict(registro_id=r.registro_id,versao=r.versao_rascunho,
                lacre=r.lacre_conteudo,respostas={'2.6':'Correção sintética (fictícia).'}))
        protegido=s.get(RascunhoForm1Integral,regs[8]['registro_id'])
        antes=deepcopy(protegido.conteudo)
    return dict(comando_id='CORRECAO-TESTE',alteracoes=itens,
                protegidos=[regs[8]['registro_id']]),antes


def test_atualizacao_sistema_idempotente_preserva_protegido_e_autoria(destino_vazio):
    plano,antes=preparar(destino_vazio)
    with Session(destino_vazio) as s:
        r=s.get(RascunhoForm1Integral,plano['alteracoes'][0]['registro_id'])
        autoria=(r.salvo_por,r.salvo_em)
    resultado=atualizar(destino_vazio,plano,teste=True)
    assert resultado['permitido']
    assert atualizar(destino_vazio,plano,teste=True)['reexecutado']
    with Session(destino_vazio) as s:
        r=s.get(RascunhoForm1Integral,plano['alteracoes'][0]['registro_id'])
        assert (r.salvo_por,r.salvo_em)==autoria
        assert r.versao_rascunho==plano['alteracoes'][0]['versao']+1
        assert s.get(RascunhoForm1Integral,plano['protegidos'][0]).conteudo==antes
        eventos=list(s.scalars(select(Evento).where(Evento.tipo_evento=='atualizar_importacao_form1')))
        assert len(eventos)==2
        assert all(e.ator_tipo=='sistema' and e.ator_id=='importador_inventario' for e in eventos)
        assert all('conteudo_anterior' in e.conteudo for e in eventos)
        assert s.get(Comando,plano['comando_id']).conta_id is None
        hashes={e.id:e.hash for e in eventos}
    motivo='Correção sintética autorizada pelo responsável fictício.'
    assert complementar_autorizacao(destino_vazio,plano['comando_id'],motivo,teste=True)['quantidade']==2
    assert complementar_autorizacao(destino_vazio,plano['comando_id'],motivo,teste=True)['reexecutado']
    from app.historico_importacao import correcoes_importacao
    from app.modelos import Conta
    from fastapi.testclient import TestClient
    from app.main import app
    with Session(destino_vazio) as s:
        for eid,h in hashes.items():assert s.get(Evento,eid).hash==h
        rid=plano['alteracoes'][0]['registro_id']
        assert correcoes_importacao(s,rid)[0]['motivo']==motivo
        r=s.get(RascunhoForm1Integral,rid)
        conta=s.scalar(select(Conta).where(Conta.pessoa_id==r.salvo_por))
        conta.ativa=True;cid=conta.id;s.commit()
    pagina=TestClient(app).get(f'/registros/{rid}?conta_id={cid}')
    assert pagina.status_code==200
    assert 'Histórico do Registro' in pagina.text
    assert 'id="historico-correcoes-carga"' in pagina.text[pagina.text.rindex('<section'):]
    assert f'/registros/{rid}?conta_id={cid}#historico-correcoes-carga' in pagina.text
    assert motivo in pagina.text and 'Autor: sistema' in pagina.text


@pytest.mark.parametrize('defeito',['versao','alternativa','protegido'])
def test_recusa_reverte_toda_atualizacao(destino_vazio,defeito):
    plano,_=preparar(destino_vazio)
    if defeito=='versao':plano['alteracoes'][1]['versao']+=1
    if defeito=='alternativa':plano['alteracoes'][1]['respostas']={'5.1':['ALTERNATIVA-INEXISTENTE-TESTE']}
    if defeito=='protegido':plano['protegidos'].append(plano['alteracoes'][1]['registro_id'])
    with pytest.raises(ValueError):atualizar(destino_vazio,plano,teste=True)
    with Session(destino_vazio) as s:
        r=s.get(RascunhoForm1Integral,plano['alteracoes'][0]['registro_id'])
        assert r.versao_rascunho==plano['alteracoes'][0]['versao']
        assert r.lacre_conteudo==plano['alteracoes'][0]['lacre']
        assert s.scalar(select(func.count()).select_from(Evento).where(Evento.tipo_evento=='atualizar_importacao_form1'))==0


def test_catalogo_novo_preserva_codigos_e_listas():
    from app import rev22_form1 as rev
    antigo=rev.definicoes('1b3562e336717d0eac89f141c89377c359e9de5ae0d2fac81d73f79e2090fbb5')
    novo=rev.definicoes()
    assert set(antigo)==set(novo)
    for key,q in antigo.items():
        assert set(q['options'])<=set(novo[key]['options'])
        assert q['kind']==novo[key]['kind'] and q['conditions']==novo[key]['conditions']
    categorias=set(novo['5.1']['options'])-set(antigo['5.1']['options'])
    assert len(categorias)==1
    for key in ('3.4.2','4.2.5.1','6.2.2','9.2.2','10.4'):assert categorias<=set(novo[key]['options'])
    opcoes_novas = set(novo['8.2']['options']) - set(antigo['8.2']['options'])
    assert opcoes_novas == {
        'CadFT',
        'CONTROLE_HORA_EXTRA',
        'Ouvidoria Geral',
        'Preços Públicos',
        'UPLog',
    }
    assert novo['8.2']['options'][-2:]==['A confirmar','Outro']


def test_selo_vem_do_catalogo_e_aparece_em_registro_anterior(sessao,monkeypatch):
    from app import rev22_form1 as rev
    from testes.test_conferencia_interna_form1_integral_8ac import _preparar
    from fastapi.testclient import TestClient
    from app.main import app
    antigo='1b3562e336717d0eac89f141c89377c359e9de5ae0d2fac81d73f79e2090fbb5'
    rid=_preparar(sessao,'SELO-FICTICIO')['registro_id']
    r=sessao.get(RascunhoForm1Integral,rid)
    rev.adotar(sessao,comando_id='SELO-ADOTAR',conta_id='CONTA-G1',registro_id=rid,
               versao_lida=r.versao_rascunho,confirmar=True)
    conteudo=deepcopy(r.conteudo);conteudo['revisao_22']['catalogo_sha256']=antigo
    from app.rascunho_form1_integral import _lacre
    r.conteudo=conteudo;r.lacre_conteudo=_lacre(conteudo);sessao.commit()
    cliente=TestClient(app)
    for bloco in (3,4,5,6,9,10):
        tela=cliente.get(f'/registros/{rid}/form1-rev22?conta_id=CONTA-G1&bloco={bloco}')
        assert tela.status_code==200
        assert 'class="selo-sensivel"' in tela.text
    original=rev.definicoes
    def sem_marcas(lacre=None):
        defs=original(lacre)
        for q in defs.values():q['option_attributes']={}
        return defs
    monkeypatch.setattr('app.rotas_rev22_form1.definicoes',sem_marcas)
    tela=cliente.get(f'/registros/{rid}/form1-rev22?conta_id=CONTA-G1&bloco=5')
    assert 'class="selo-sensivel"' not in tela.text
    sessao.refresh(r)
    assert r.conteudo==conteudo
