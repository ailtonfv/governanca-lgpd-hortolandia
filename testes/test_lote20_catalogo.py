"""Compatibilidade editorial com dados sintéticos; catálogo permanece privado."""
import re
from unittest.mock import patch
import pytest
from fastapi.testclient import TestClient
from app import rev22_form1 as rev
from app.main import app
from app.modelos import RascunhoForm1Integral
from testes.test_conferencia_interna_form1_integral_8ac import _preparar

ANTERIOR = '6caa5e834c7c7efccb6c4b95f31707c21ece966c8e872a5dc2bc35d49143dd23'


def test_registro_anterior_preserva_codigo_e_exibe_rotulo(sessao, tmp_path):
    # Arrange: salvar usando exatamente o catálogo anterior.
    antigo = rev.PASTA_CATALOGOS / f'form1_rev22_{ANTERIOR}_privado.json'
    (tmp_path / 'form1_rev22_privado.json').write_bytes(antigo.read_bytes())
    preparado = _preparar(sessao, 'CATALOGO-FICTICIO')
    rid = preparado['registro_id']
    r = sessao.get(RascunhoForm1Integral, rid)
    with patch.object(rev, 'LACRE', ANTERIOR), patch.object(rev, 'PASTA_CATALOGOS', tmp_path):
        assert rev.adotar(sessao, comando_id='ADOTAR-CATALOGO-FICTICIO', conta_id='CONTA-G1',
                         registro_id=rid, versao_lida=r.versao_rascunho, confirmar=True)['permitido']
        assert rev.salvar(sessao, comando_id='SALVAR-CATALOGO-FICTICIO', conta_id='CONTA-G1',
                         registro_id=rid, versao_lida=r.versao_rascunho, bloco=8,
                         respostas={'8.1':'Digital','8.2':['SEGUOIA']})['permitido']
    sessao.commit()
    # Act: abrir com o catálogo novo, sem trocar o valor da resposta.
    tela = TestClient(app).get(f'/registros/{rid}/form1-rev22?conta_id=CONTA-G1&bloco=8')
    # Assert: página íntegra e alternativa anterior selecionada.
    assert tela.status_code == 200
    assert re.search(r'value="SEGUOIA"[^>]*checked[^>]*>\s*Sequoia', tela.text)
    sessao.refresh(r)
    assert r.conteudo['respostas']['8.2'] == ['SEGUOIA']


def test_catalogo_adulterado_continua_recusado(tmp_path, monkeypatch):
    raw = (rev.PASTA_CATALOGOS / 'form1_rev22_privado.json').read_bytes()
    (tmp_path / 'form1_rev22_privado.json').write_bytes(raw + b' ')
    monkeypatch.setattr(rev, 'PASTA_CATALOGOS', tmp_path)
    with pytest.raises(ValueError, match='divergente'):
        rev.definicoes()


def test_outro_exige_e_preserva_complemento_sem_regra_nova(sessao):
    preparado = _preparar(sessao, 'OUTRO-FICTICIO')
    rid = preparado['registro_id']; r = sessao.get(RascunhoForm1Integral, rid)
    assert rev.adotar(sessao, comando_id='ADOTAR-OUTRO-FICTICIO', conta_id='CONTA-G1',
                     registro_id=rid, versao_lida=r.versao_rascunho, confirmar=True)['permitido']
    args=dict(conta_id='CONTA-G1', registro_id=rid, versao_lida=r.versao_rascunho,
              bloco=8, respostas={'8.1':'Digital','8.2':['Outro']})
    with pytest.raises(ValueError):
        rev.salvar(sessao, comando_id='SEM-COMPLEMENTO-FICTICIO', **args)
    assert rev.salvar(sessao, comando_id='COM-COMPLEMENTO-FICTICIO',
                      complementos={'8.2':'Sistema sintético fictício'}, **args)['permitido']
    assert r.conteudo['complementos']['8.2']=='Sistema sintético fictício'
