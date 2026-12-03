from app.rev22_form1 import definicoes, orientacao_sem_marcadores


def test_orientacoes_do_catalogo_nao_perdem_conteudo():
    for q in definicoes().values():
        fonte = q.get('help', '')
        if fonte.strip():
            assert orientacao_sem_marcadores(fonte).strip(), q['id']


def test_orientacoes_criticas_conservam_texto_sem_controles_desenhados():
    qs = definicoes()
    for key in ('4.1.1', '4.1.2', '11.1'):
        fonte = qs[key]['help']
        resultado = orientacao_sem_marcadores(fonte)
        assert resultado
        assert '☐' not in resultado and '○' not in resultado
        # Cada trecho original permanece, apenas sem o marcador visual.
        for linha in fonte.splitlines():
            for trecho in linha.replace('○', '☐').split('☐'):
                if trecho.strip():
                    assert trecho.strip() in resultado
