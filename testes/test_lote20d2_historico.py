from fastapi.testclient import TestClient
from app.main import app
from testes.test_conferencia_interna_form1_integral_8ac import _preparar


def test_historico_vazio_e_ultima_secao_e_link_na_sessao(sessao):
    rid = _preparar(sessao, 'HISTORICO-FICTICIO')['registro_id']
    resposta = TestClient(app).get(f'/registros/{rid}?conta_id=CONTA-G1')
    assert resposta.status_code == 200
    html = resposta.text
    ultima_secao = html[html.rindex('<section'):]
    assert 'id="historico-correcoes-carga"' in ultima_secao
    assert 'Nenhuma correção registrada.' in ultima_secao
    assert f'/registros/{rid}?conta_id=CONTA-G1#historico-correcoes-carga' in html
