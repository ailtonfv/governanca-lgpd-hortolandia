from app.rev22_form1 import orientacao_sem_marcadores, definicoes

def test_orientacao_retira_lista_desenhada_e_conserva_explicacao():
    assert orientacao_sem_marcadores('Explique o fluxo.\n☐ Exemplo A ☐ Exemplo B\nNão informe dados pessoais.\nSe Sim:')=='Explique o fluxo.\nAlternativas: Exemplo A; Exemplo B\nNão informe dados pessoais.'
    for q in definicoes().values():
        ajuda=orientacao_sem_marcadores(q.get('help',''))
        assert '☐' not in ajuda
        assert not ajuda.lower().rstrip().endswith('se sim:')
