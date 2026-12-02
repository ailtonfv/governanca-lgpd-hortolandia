from pathlib import Path
from fastapi.testclient import TestClient
from app.main import app
from app.consultas_interface import rotulo_interface

def test_servico_acentuado_e_erros_sem_ficticia_na_base_real(monkeypatch):
    assert rotulo_interface('Servico')=='Serviço'
    monkeypatch.setenv('BANCO_NOME','lgpd_demo_1512')
    cliente=TestClient(app, client=('127.0.0.1',51220))
    for url in ['/central?conta_id=INEXISTENTE','/?conta_id=INEXISTENTE']:
        resposta=cliente.get(url)
        assert resposta.status_code==404
        assert 'fictícia' not in resposta.text

def test_mensagem_canais_condicionada_ao_ambiente():
    from app.main import paginas
    fonte=(Path(__file__).parents[1]/'app/paginas/registro.html').read_text(encoding='utf-8')
    inicio=fonte.index('{% if dados_reais_demonstracao() %}Registro importado')
    trecho=fonte[inicio:fonte.index('{% endif %}',inicio)+len('{% endif %}')]
    template=paginas.env.from_string(trecho)
    assert template.render(dados_reais_demonstracao=lambda:True)=='Registro importado do Inventário de Dados, sem declaração de canais na abertura.'
    assert template.render(dados_reais_demonstracao=lambda:False).startswith('Registro histórico')
