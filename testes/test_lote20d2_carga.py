from copy import deepcopy
import pytest
from sqlalchemy.orm import Session
from app.modelos import RascunhoForm1Integral
from app.rascunho_form1_integral import _lacre
from scripts.atualizar_inventario import atualizar
from testes.test_lote20c_atualizacao import preparar
from testes.test_lote20_carga import destino_vazio


@pytest.mark.parametrize('invalido', [False, True])
def test_correcao_conjunto_preserva_outros_e_recusa_alternativa_inexistente(destino_vazio, invalido):
    plano, _ = preparar(destino_vazio)
    plano['alteracoes'] = plano['alteracoes'][:1]
    item = plano['alteracoes'][0]
    with Session(destino_vazio) as s:
        r = s.get(RascunhoForm1Integral, item['registro_id'])
        novo = deepcopy(r.conteudo)
        novo['respostas']['10.1'] = 'Sim'
        novo['conjuntos_rev22']['10'] = [
            {'id': 'alvo-ficticio', 'respostas': {'10.3': ['Sistema']}, 'complementos': {}},
            {'id': 'preservado-ficticio', 'respostas': {'10.3': ['Protocolo']}, 'complementos': {}}]
        r.conteudo = novo; r.lacre_conteudo = _lacre(novo); s.commit()
        item['lacre'] = r.lacre_conteudo
        antes = deepcopy(novo)
    item['conjuntos'] = [{'bloco': 10, 'id': 'alvo-ficticio',
        'respostas': {'10.3': ['Sistema', 'INEXISTENTE' if invalido else 'Outro']},
        'complementos': {'10.3': 'Meio complementar fictício.'}}]
    plano['motivo_autorizacao'] = 'Decisão do responsável fictício.'
    if invalido:
        with pytest.raises(ValueError): atualizar(destino_vazio, plano, teste=True)
    else:
        assert atualizar(destino_vazio, plano, teste=True)['permitido']
    with Session(destino_vazio) as s:
        depois = s.get(RascunhoForm1Integral, item['registro_id']).conteudo
        if invalido:
            assert depois == antes
        else:
            assert depois['conjuntos_rev22']['10'][1] == antes['conjuntos_rev22']['10'][1]
            assert depois['conjuntos_rev22']['10'][0]['complementos']['10.3'] == 'Meio complementar fictício.'


def test_correcao_categoria_e_complemento_preserva_demais_campos(destino_vazio):
    plano, _ = preparar(destino_vazio)
    plano['alteracoes'] = plano['alteracoes'][:1]
    item = plano['alteracoes'][0]
    item['respostas'] = {'5.1': ['Nome', 'Outro']}
    item['complementos'] = {'5.1': 'Categoria fictícia.'}
    with Session(destino_vazio) as s:
        antes = deepcopy(s.get(RascunhoForm1Integral, item['registro_id']).conteudo)
    assert atualizar(destino_vazio, plano, teste=True)['permitido']
    with Session(destino_vazio) as s:
        depois = s.get(RascunhoForm1Integral, item['registro_id']).conteudo
        assert depois['respostas']['5.1'] == ['Nome', 'Outro']
        assert depois['complementos']['5.1'] == 'Categoria fictícia.'
        for key, value in antes['respostas'].items():
            if key != '5.1': assert depois['respostas'][key] == value


def test_correcao_textual_registra_autorizacao_sem_alterar_resto(destino_vazio):
    from app.historico_importacao import correcoes_importacao
    plano, _ = preparar(destino_vazio)
    plano['alteracoes'] = plano['alteracoes'][:1]
    item = plano['alteracoes'][0]
    with Session(destino_vazio) as s:
        antes = deepcopy(s.get(RascunhoForm1Integral, item['registro_id']).conteudo)
    item['respostas'] = {'2.6': 'Frase corrigida fictícia. Demais informações preservadas.'}
    plano['motivo_autorizacao'] = 'Autorização fictícia para correção textual.'
    atualizar(destino_vazio, plano, teste=True)
    with Session(destino_vazio) as s:
        depois = s.get(RascunhoForm1Integral, item['registro_id']).conteudo
        for key, value in antes['respostas'].items():
            if key != '2.6': assert depois['respostas'][key] == value
        evento = correcoes_importacao(s, item['registro_id'])[-1]
        assert evento['autor'] == 'sistema'
        assert evento['motivo'] == plano['motivo_autorizacao']


def test_retirada_setor_inferido_preserva_pendencia_e_registro_protegido(destino_vazio):
    from app.historico_importacao import correcoes_importacao

    plano, protegido_antes = preparar(destino_vazio)
    plano['alteracoes'] = plano['alteracoes'][:1]
    item = plano['alteracoes'][0]
    rid = item['registro_id']
    item['respostas'] = {'14.1': 'Sim', '14.1.1': 'Pendência sintética.', '14.1.2': 'Setor inferido.'}
    atualizar(destino_vazio, plano, teste=True)
    with Session(destino_vazio) as s:
        rascunho = s.get(RascunhoForm1Integral, rid)
        respostas_esperadas = deepcopy(rascunho.conteudo['respostas'])
        del respostas_esperadas['14.1.2']
        item.update(versao=rascunho.versao_rascunho, lacre=rascunho.lacre_conteudo,
                    respostas={'14.1.2': None})
    plano['comando_id'] = 'RETIRADA-SETOR-TESTE'
    plano['motivo_autorizacao'] = 'Autorização sintética para retirada de informação inferida.'
    atualizar(destino_vazio, plano, teste=True)
    with Session(destino_vazio) as s:
        rascunho = s.get(RascunhoForm1Integral, rid)
        protegido = s.get(RascunhoForm1Integral, plano['protegidos'][0])
        assert rascunho.conteudo['respostas'] == respostas_esperadas
        assert protegido.conteudo == protegido_antes
        evento = correcoes_importacao(s, rid)[-1]
        assert evento['autor'] == 'sistema'
        assert evento['motivo'] == plano['motivo_autorizacao']
