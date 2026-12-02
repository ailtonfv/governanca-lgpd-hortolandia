"""Lote 20C: dados sintéticos, nunca a base da vistoria."""
import re
from fastapi.testclient import TestClient
from app.main import app
from app.banco import motor
from sqlalchemy.orm import Session
from app.consultas_interface import usuarios_demonstracao
from scripts import carga_inventario as carga
from testes.test_lote20_carga import massa_sintetica, destino_vazio


def test_troca_seis_contas_importadas_ida_volta_e_mensagem(destino_vazio, monkeypatch):
    plano, autores = massa_sintetica()
    for i, autor in enumerate(autores['autores'], 1): autor['matricula'] = f'IMPORT-TEST-{i:02d}'
    carga.carregar(destino_vazio, plano, autores, teste=True, acesso_demonstrativo=True)
    monkeypatch.setenv('BANCO_NOME', 'lgpd_demo_1512')
    cliente = TestClient(app, client=('127.0.0.1',51220))
    ids = [a['matricula'] for a in autores['autores']]
    for cid in ids + ids[::-1]:
        pagina = cliente.get('/central', params={'conta_id':cid,'troca':'1','entrar':'true'})
        assert pagina.status_code == 200
        assert 'name="entrar" value="true"' in pagina.text
        seletor = re.search(r'<select id="conta_id".*?</select>', pagina.text, re.S)[0]
        assert set(re.findall(r'<option value="([^"]+)"',seletor)) == set(ids)
        assert re.search(r'<option value="'+cid+r'" selected',seletor)
        assert '(fictício)' not in seletor
        assert 'Unidade sintética' in seletor
    erro = cliente.get('/central?conta_id=NAO-EXISTE-TESTE')
    assert erro.status_code == 404
    assert 'A conta não existe ou está inativa.' in erro.text
    assert 'fictícia' not in erro.text
    monkeypatch.setenv('BANCO_NOME', motor.url.database)
    with Session(motor) as sessao:
        assert usuarios_demonstracao(sessao, ids[0]) == []
    assert 'A conta fictícia não existe ou está inativa.' in cliente.get('/central?conta_id=NAO-EXISTE-TESTE').text
