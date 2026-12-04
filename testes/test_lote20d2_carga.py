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
