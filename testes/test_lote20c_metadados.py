from app.identidade_demonstrativa import metadado_identidade_demo

def test_identificacao_demo_usa_papel_unidade_e_nao_inventa_email(monkeypatch):
    identidade={'nome':'Autor de teste','designacoes':[{'papel':'responsavel_registro','unidade':'Secretaria de teste'},{'papel':'preenchedor','unidade':'Secretaria de teste'}]}
    monkeypatch.setenv('BANCO_NOME','lgpd_demo_1512')
    assert metadado_identidade_demo(identidade,'0.1')=='Autor de teste'
    assert metadado_identidade_demo(identidade,'0.2')=='APA — Secretaria de teste'
    assert metadado_identidade_demo(identidade,'0.3')=='não informado'
    monkeypatch.setenv('BANCO_NOME','ambiente_ficticio_teste')
    assert metadado_identidade_demo(identidade,'0.2')=='Cadastro funcional autorizado indisponível nesta demonstração.'
