"""Dados integralmente sintéticos; nunca ler o plano ou autores da entrega."""
from types import SimpleNamespace
import pytest
from sqlalchemy import select,func,text
from sqlalchemy.orm import Session
from app.banco import motor
from app.modelos import (Base,Registro,Conta,Pessoa,Evento,EventoAuditoria,ParticipacaoForm2,
    RascunhoForm1Integral,ConferenciaInternaForm1Integral,ContextoAtuacao)
from scripts import carga_inventario as carga


def massa_sintetica():
    autores={'autores':[{'chave':f'A{i}','nome':f'Autor sintético {i} (fictício)',
                         'matricula':f'MAT-FICT-INV-{i:02d}'} for i in range(1,7)]}
    casos=[]
    for n,uid in enumerate([1,1,2,3,3,3,4,5,1,1,6],1):
        nome=f'Objeto sintético {n} (fictício)'
        respostas={'1.2':'Serviço','1.3':nome,'1.4':'Sim','2.6':'Fluxo sintético de teste.',
                   '3.1':'Sim','4.1':['Outro'],'5.1':['Nome'],'6.1':['Do próprio titular']}
        extras={'4.1':'Público sintético (fictício).'}
        grupos={'3':[{'respostas':{'3.2':'Outro','3.3':f'Participante sintético {i}',
                                    '3.4':['Consulta dados']},'complementos':{'3.2':'Participante fictício.'}}
                      for i in (1,2)]}
        if n!=10:
            respostas.update({'7.1':['Consulta'],'8.1':'Digital','9.2':'A confirmar','10.1':'Sim',
                              '11.2':'A confirmar','12.1':'Em definição','13.1':['A confirmar'],
                              '14.1':'Sim','14.1.1':'Pendência sintética (fictícia).'})
            grupos['10']=[{'respostas':{'10.2':'Outro','10.2.1':'Destino sintético',
                                        '10.3':['Sistema']},'complementos':{'10.2':'Destino fictício.'}}]
        casos.append({'numero':n,'nome':nome,'tipo':'servico','autor':f'A{uid}',
                      'unidade':{'id':f'UNID-INV-{uid}','nome':f'Unidade sintética {uid}'},
                      'contexto':{'nome':f'Contexto sintético {n}','descricao':'Descrição sintética (fictícia).'},
                      'respostas':respostas,'complementos':extras,'conjuntos':grupos})
    return {'casos':casos},autores


@pytest.fixture
def destino_vazio(banco_limpo,monkeypatch):
    assert motor.url.database.endswith('_teste')
    monkeypatch.setattr(carga,'TESTE',motor.url.database)
    tabelas=', '.join('"'+t.name+'"' for t in Base.metadata.sorted_tables)
    with motor.begin() as c:c.execute(text(f'TRUNCATE {tabelas} RESTART IDENTITY CASCADE'))
    return motor


def test_carga_completa_onze_salvos_sem_apresentacao_e_contas_inativas(destino_vazio):
    # Arrange: onze planos fictícios com conjuntos; caso 10 só até bloco 6.
    plano,autores=massa_sintetica()
    # Act: a mesma função usada pela carga autorizada.
    resultado=carga.carregar(destino_vazio,plano,autores,teste=True)
    # Assert: autoria, integridade dos dados, pendências e estados finais.
    assert [x['caso'] for x in resultado]==list(range(1,12))
    with Session(motor) as s:
        assert s.scalar(select(func.count()).select_from(Registro))==11
        assert s.scalar(select(func.count()).select_from(Conta).where(Conta.ativa))==0
        assert s.scalar(select(func.count()).select_from(Pessoa))==6
        assert s.scalar(select(func.count()).select_from(ParticipacaoForm2))==0
        assert s.scalar(select(func.count()).select_from(ConferenciaInternaForm1Integral))==0
        for item,previsto in zip(resultado,plano['casos']):
            r=s.get(RascunhoForm1Integral,item['registro_id'])
            assert r.conteudo['respostas']['2.6']==previsto['respostas']['2.6']
            assert len(r.conteudo['conjuntos_rev22']['3'])==2
            if item['caso']==10:
                from app.rev22_form1 import definicoes
                assert all(definicoes()[k]['block']<=6 for k in r.conteudo['respostas'])
                assert not r.conteudo['conjuntos_rev22'].get('10')
        registros=list(s.scalars(select(Registro)))
        assert all(r.estado_atual=='em_andamento' for r in registros)
        assert all(s.get(Pessoa,r.criado_por).nome.startswith('Autor sintético') for r in registros)
        tipos=set(s.scalars(select(Evento.tipo_evento)))
        assert not any('apresent' in t or 'confirmar_conferencia' in t for t in tipos)
        auditorias=list(s.scalars(select(EventoAuditoria).where(EventoAuditoria.tipo_evento=='importacao_inventario_form1')))
        assert len(auditorias)==11


def test_falha_no_sexto_reverte_tudo(destino_vazio):
    plano,autores=massa_sintetica()
    with pytest.raises(ValueError,match='Falha simulada'):
        carga.carregar(destino_vazio,plano,autores,teste=True,falhar_apos=6)
    with Session(motor) as s:
        for modelo in (Registro,Conta,Pessoa,Evento,ContextoAtuacao):
            assert s.scalar(select(func.count()).select_from(modelo))==0


def test_segunda_carga_recusada_sem_duplicar(destino_vazio):
    plano,autores=massa_sintetica()
    carga.carregar(destino_vazio,plano,autores,teste=True)
    with pytest.raises(ValueError,match='destino já contém'):
        carga.carregar(destino_vazio,plano,autores,teste=True)
    with Session(motor) as s:assert s.scalar(select(func.count()).select_from(Registro))==11


def test_so_conta_existente_tambem_recusa(destino_vazio):
    with Session(motor) as s,s.begin():
        s.add(Pessoa(id='P-TESTE',nome='Pessoa fictícia',matricula='MAT-FICT-999'))
        s.flush();s.add(Conta(id='C-TESTE',pessoa_id='P-TESTE',ativa=False))
    plano,autores=massa_sintetica()
    with pytest.raises(ValueError,match='destino já contém'):
        carga.carregar(destino_vazio,plano,autores,teste=True)


def test_matricula_pendente_recusada_antes_de_conectar():
    plano,autores=massa_sintetica();autores['autores'][0]['matricula']=None
    with pytest.raises(ValueError,match='não informada'):carga.validar_plano(plano,autores)


def test_nota_interna_e_cpf_no_arquivo_de_autoria_recusados():
    plano,autores=massa_sintetica();plano['casos'][0]['respostas']['2.6']='(TI, 26/11)'
    with pytest.raises(ValueError,match='Nota interna'):carga.validar_plano(plano,autores)
    plano,autores=massa_sintetica();autores['autores'][0]['cpf']='DADO-FICTICIO'
    with pytest.raises(ValueError,match='somente chave'):carga.validar_plano(plano,autores)


def test_caso10_nao_pode_receber_bloco7():
    plano,autores=massa_sintetica();plano['casos'][9]['respostas']['7.1']=['Consulta']
    with pytest.raises(ValueError,match='7 a 14'):carga.validar_plano(plano,autores)


def test_destino_antigo_nunca_aceito():
    falso=SimpleNamespace(dialect=SimpleNamespace(name='postgresql'),url=SimpleNamespace(database='lgpd_vistoria_antiga'))
    for teste in (True,False):
        with pytest.raises(ValueError,match='Destino'):carga.validar_destino(falso,teste=teste)


def test_pergunta_desconhecida_nao_e_descartada(destino_vazio):
    plano,autores=massa_sintetica();plano['casos'][0]['respostas']['999.1']='Dado sintético'
    with pytest.raises(ValueError,match='desconhecida'):carga.carregar(destino_vazio,plano,autores,teste=True)


def test_erro_de_condicional_reverte(destino_vazio):
    plano,autores=massa_sintetica();plano['casos'][3]['respostas'].update({'2.12':'Não','2.12.1':'Referência fictícia'})
    with pytest.raises(ValueError):carga.carregar(destino_vazio,plano,autores,teste=True)
    with Session(motor) as s:assert s.scalar(select(func.count()).select_from(Registro))==0


def test_acesso_demonstrativo_explicito_usa_matricula_sem_senha(destino_vazio):
    plano,autores=massa_sintetica()
    carga.carregar(destino_vazio,plano,autores,teste=True,acesso_demonstrativo=True)
    with Session(motor) as s:
        contas=list(s.scalars(select(Conta)))
        assert len(contas)==6 and all(c.ativa for c in contas)
        assert {c.id for c in contas}=={a['matricula'] for a in autores['autores']}
        assert all(c.id==s.get(Pessoa,c.pessoa_id).matricula for c in contas)
        eventos=list(s.scalars(select(EventoAuditoria).where(EventoAuditoria.tipo_evento=='importacao_inventario_form1')))
        assert len(eventos)==11
        assert all(e.conteudo['acesso_demonstrativo_por_matricula'] for e in eventos)
