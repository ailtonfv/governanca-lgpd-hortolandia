"""Apresentação por ambiente, com pessoas sintéticas e banco de teste."""
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import select
from app.main import app
from app.banco import motor
from app.modelos import Pessoa
from app.identidade_demonstrativa import identidade_demonstrativa, aviso_demonstracao

AVISO_REAL = 'Demonstração com dados reais de processos da Prefeitura. Nenhum dado de munícipe.'
AVISO_FICTICIO = 'Ambiente de demonstração — utilize exclusivamente dados fictícios.'


@pytest.mark.parametrize('real', [False, True])
def test_central_nome_e_aviso_por_base_sem_alterar_cadastro(monkeypatch, sessao, real):
    # Arrange: a conexão permanece no _teste; só a configuração de apresentação muda.
    assert motor.url.database.endswith('_teste')
    antes = list(sessao.execute(select(Pessoa.id, Pessoa.nome)).all())
    monkeypatch.setenv('BANCO_NOME', 'lgpd_demo_1512' if real else 'ambiente_ficticio_teste')
    # Act
    resposta = TestClient(app, client=('127.0.0.1', 51220)).get('/central?conta_id=CONTA-A1&entrar=true')
    # Assert
    assert resposta.status_code == 200
    assert (AVISO_REAL if real else AVISO_FICTICIO) in resposta.text
    assert (AVISO_FICTICIO if real else AVISO_REAL) not in resposta.text
    faixa = resposta.text.split('class="faixa-sessao"', 1)[1].split('</div>', 1)[0]
    assert 'Servidor Alfa' in faixa
    assert ('(fictício)' in faixa) is (not real)
    assert ('Trocar servidor fictício' in resposta.text) is (not real)
    assert list(sessao.execute(select(Pessoa.id, Pessoa.nome)).all()) == antes


@pytest.mark.parametrize('real', [False, True])
def test_erro_navegavel_respeita_aviso_da_base(monkeypatch, real):
    monkeypatch.setenv('BANCO_NOME', 'lgpd_demo_1512' if real else 'ambiente_ficticio_teste')
    resposta = TestClient(app).get('/pagina-inexistente-lote20')
    assert resposta.status_code == 404
    assert (AVISO_REAL if real else AVISO_FICTICIO) in resposta.text


@pytest.mark.parametrize('real', [False, True])
def test_rotulo_nao_duplica_sufixo_e_preserva_nome(monkeypatch, real):
    monkeypatch.setenv('BANCO_NOME', 'lgpd_demo_1512' if real else 'ambiente_ficticio_teste')
    esperado = 'Pessoa de teste' if real else 'Pessoa de teste (fictício)'
    assert identidade_demonstrativa('Pessoa de teste') == esperado
    assert identidade_demonstrativa('Pessoa de teste (fictício)') == esperado
    assert identidade_demonstrativa(None) is None
    assert aviso_demonstracao('Aviso anterior.') == (AVISO_REAL if real else 'Aviso anterior.')


@pytest.mark.parametrize('real', [False, True])
def test_dashboard_configura_mesmo_aviso_sem_mudar_contagens(monkeypatch, real):
    from app.dashboard.rotas import paginas
    monkeypatch.setenv('BANCO_NOME', 'lgpd_demo_1512' if real else 'ambiente_ficticio_teste')
    renderizado = paginas.env.from_string('{{ aviso_demonstracao() }}').render()
    assert renderizado == (AVISO_REAL if real else AVISO_FICTICIO)
