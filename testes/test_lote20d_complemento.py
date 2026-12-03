from uuid import uuid4
from app import rev22_form1 as rev
from app.modelos import RascunhoForm1Integral
from testes.test_conferencia_interna_form1_integral_8ac import _preparar


def test_complemento_desmarcado_descartado_no_servidor(sessao):
    rid=_preparar(sessao,'QUAL-20D')['registro_id']
    r=sessao.get(RascunhoForm1Integral,rid)
    rev.adotar(sessao,comando_id='QUAL-ADOTAR',conta_id='CONTA-G1',registro_id=rid,
               versao_lida=r.versao_rascunho,confirmar=True)
    for respostas,extras in [({'4.1.2':['Outra situação']},{'4.1.2':'Texto fictício'}),
                            ({'4.1.2':['Nenhuma identificada']},{'4.1.2':'Texto forjado fictício'})]:
        assert rev.salvar(sessao,comando_id=str(uuid4()),conta_id='CONTA-G1',registro_id=rid,
            versao_lida=r.versao_rascunho,bloco=4,respostas=respostas,complementos=extras)['permitido']
    assert '4.1.2' not in r.conteudo['complementos']
    # Seleção única recebe a mesma proteção.
    for valor in ('Outro',rev.definicoes()['2.1']['options'][0]):
        assert rev.salvar(sessao,comando_id=str(uuid4()),conta_id='CONTA-G1',registro_id=rid,
            versao_lida=r.versao_rascunho,bloco=2,respostas={'2.1':valor},
            complementos={'2.1':'Texto fictício'})['permitido']
    assert '2.1' not in r.conteudo['complementos']
