from app.rev22_form1 import LACRE
from app.pontos_atencao_form1 import (
    ATENCAO, PRIORITARIA, SEM_CONTROLE_FISICO, pendencias, pontos_do_form1,
)


def conteudo(respostas=None, *, conjuntos=None, complementos=None):
    return {'revisao_22': {'catalogo_sha256': LACRE}, 'respostas': respostas or {},
            'conjuntos_rev22': conjuntos or {}, 'complementos': complementos or {}}


def pontos(respostas=None, **kwargs):
    return {p['codigo']: p for p in pontos_do_form1(conteudo(respostas, **kwargs))}


def test_g_usa_atributo_do_catalogo_e_prioriza_menores():
    assert 'G' not in pontos({'5.1': ['Fotografia ou imagem']})
    dados = {'5.1': ['Opinião política']}
    assert pontos(dados)['G']['nivel'] == ATENCAO
    assert pontos({**dados, '4.1.1': ['Crianças']})['G']['nivel'] == PRIORITARIA


def test_r2_exige_conta_pessoal_ou_gratuita_e_prioriza_qualquer_sensivel():
    assert 'R2' not in pontos({'11.1': ['Nuvem institucional']})
    for conta in ('NUVEM_CONTA_PESSOAL_SERVIDOR', 'NUVEM_CONTA_GRATUITA_SETOR'):
        dados = {'11.1': [conta]}
        assert pontos(dados)['R2']['nivel'] == ATENCAO
        assert pontos({**dados, '5.1': ['Dados genéticos']})['R2']['nivel'] == PRIORITARIA


def test_r3_aceita_pessoal_e_ambos():
    for valor in ('Pessoal', 'Ambos'):
        assert pontos({'WPP.1': valor})['R3']['nivel'] == ATENCAO
    for valor in ('Institucional ou corporativo', 'A confirmar'):
        assert 'R3' not in pontos({'WPP.1': valor})


def test_r4_depende_de_papel_e_situacao_dos_armarios():
    papel = ['Papel ou documento físico']
    assert 'R4' not in pontos({'11.1': ['Planilha'], '13.1': [SEM_CONTROLE_FISICO]})
    assert 'R4' in pontos({'11.1': papel})
    assert 'R4' in pontos({'11.1': papel, '13.1': [SEM_CONTROLE_FISICO]})
    assert 'R4' not in pontos({'11.1': papel, '13.1': ['Nenhuma das situações acima']})
    outra = 'Impressões com dados pessoais podem permanecer em impressora, copiadora ou equipamento após a impressão'
    assert 'R4' not in pontos({'11.1': papel, '13.1': [outra]})


def test_r5_exige_divulgacao_e_categoria_de_midia_no_mesmo_conjunto():
    def blocos(*pares):
        return {'10': [{'respostas': {'10.8': publica, '10.4': categorias}}
                       for publica, categorias in pares]}

    assert 'R5' not in pontos(conjuntos=blocos(('Sim', ['Nome']), ('Não', ['Vídeo'])))
    assert 'R5' not in pontos(conjuntos=blocos(('A confirmar', ['Voz ou áudio'])))
    assert 'R5' not in pontos(conjuntos=blocos(('Em alguns casos', ['Fotografia ou imagem'])))
    r5 = pontos(conjuntos=blocos(('Sim', ['Voz ou áudio'])))['R5']
    assert r5['nivel'] == ATENCAO
    assert r5['titulo'] == 'Divulgação de imagem, vídeo ou voz'
    assert r5['texto'] == (
        'O serviço divulga imagem, vídeo ou voz de pessoas. Vale conferir se as pessoas foram informadas e, '
        'no caso de crianças e adolescentes, se há autorização do responsável.'
    )
    assert pontos({'4.1.1': ['Adolescentes']},
                  conjuntos=blocos(('Sim', ['Fotografia ou imagem'])))['R5']['nivel'] == PRIORITARIA


def test_r6_conta_so_ativas_editaveis_e_complementos_em_branco():
    dados = conteudo({'11.1': ['Outro'], '10.1': 'Não', '13.1': ['A confirmar']})
    por_codigo = {item['codigo']: item for item in pendencias(dados)}
    assert por_codigo['F1-11.1']['motivo'] == 'Complemento de “Outro” sem resposta'
    assert 'F1-0.2' not in por_codigo and 'F1-10.8' not in por_codigo
    assert 'F1-13.1' not in por_codigo
    dados['complementos']['11.1'] = 'Repositório sintético'
    assert 'F1-11.1' not in {p['codigo'] for p in pendencias(dados)}


def test_r6_verifica_cada_conjunto_pelo_seu_contexto():
    dados = conteudo({'10.1': 'Sim'}, conjuntos={'10': [
        {'respostas': {'10.8': 'Não'}},
        {'respostas': {'10.8': 'Sim'}},
    ]})
    assert [p['conjunto'] for p in pendencias(dados) if p['codigo'] == 'F1-10.8.1'] == [2]


def preparar_registro_sem_pontos(sessao):
    from copy import deepcopy
    from app.modelos import RascunhoForm1Integral
    from app.opcao_outro import selecionou_outro
    from app.rascunho_form1_integral import _lacre
    from app.rev22_form1 import adotar, definicoes
    from testes.test_conferencia_interna_form1_integral_8ac import _preparar

    registro = _preparar(sessao, 'SEM-PONTOS')
    rid = registro['registro_id']
    rascunho = sessao.get(RascunhoForm1Integral, rid)
    assert adotar(sessao, comando_id='SEM-PONTOS-REV22', conta_id='CONTA-G1', registro_id=rid,
                  versao_lida=rascunho.versao_rascunho, confirmar=True)['permitido']
    dados = deepcopy(rascunho.conteudo)
    for codigo, q in definicoes().items():
        if q['block'] == 0 or q['block'] in (3, 10) and codigo != f"{q['block']}.1":
            continue
        if codigo in dados['respostas']:
            continue
        alternativas = q['options']
        if q['kind'] == 'text':
            valor = 'Informação sintética para teste.'
        elif q['kind'] == 'unit':
            valor = 'UNID-NORTE'
        else:
            opcao = next((v for v in ('A confirmar', 'Não') if v in alternativas), alternativas[0])
            valor = [opcao] if q['kind'] == 'multi' else opcao
        dados['respostas'][codigo] = valor
        if selecionou_outro(valor):
            dados['complementos'][codigo] = 'Detalhe sintético.'
    assert pontos_do_form1(dados) == []
    rascunho.conteudo = dados
    rascunho.lacre_conteudo = _lacre(dados)
    sessao.commit()
    return registro


def test_secao_ausente_sem_pontos(sessao):
    from app.main import app
    from testes.apoio_entrada import ClienteAposApresentacao

    registro = preparar_registro_sem_pontos(sessao)
    resposta = ClienteAposApresentacao(app).get(
        f"/registros/{registro['registro_id']}", params={'conta_id': 'CONTA-A1'})
    assert resposta.status_code == 200
    assert 'id="pontos-de-atencao"' not in resposta.text


def test_conferencia_mostra_pontos_da_versao_apresentada_e_mantem_decisoes(sessao):
    from copy import deepcopy
    from app.main import app
    from app.modelos import RascunhoForm1Integral
    from app.rascunho_form1_integral import _lacre
    from app.rev22_form1 import adotar, salvar
    from testes.apoio_entrada import ClienteAposApresentacao
    from testes.test_conferencia_interna_form1_integral_8ac import _preparar, _solicitar

    registro = _preparar(sessao, 'R6-CONFERENCIA')
    rid = registro['registro_id']
    rascunho = sessao.get(RascunhoForm1Integral, rid)
    kwargs = {'conta_id': 'CONTA-G1', 'registro_id': rid}
    assert adotar(sessao, comando_id='R6-ADOTAR', confirmar=True,
                  versao_lida=rascunho.versao_rascunho, **kwargs)['permitido']
    assert salvar(sessao, comando_id='R6-SALVAR', bloco=4, respostas={'4.1.1': ['Crianças']},
                  versao_lida=rascunho.versao_rascunho, **kwargs)['permitido']
    assert salvar(sessao, comando_id='R6-SALVAR-SENSIVEL', bloco=5, respostas={'5.1': ['Dados genéticos']},
                  versao_lida=rascunho.versao_rascunho, **kwargs)['permitido']
    assert _solicitar(sessao, registro, versao=rascunho.versao_rascunho)['permitido']
    atual = deepcopy(rascunho.conteudo)
    atual['respostas']['5.1'] = ['Fotografia ou imagem']
    atual['respostas']['11.1'] = ['A confirmar']
    rascunho.conteudo = atual
    rascunho.lacre_conteudo = _lacre(atual)
    sessao.commit()
    assert 'F1-11.1' not in {p['codigo'] for p in pendencias(atual)}
    cliente = ClienteAposApresentacao(app)
    resposta = cliente.get(f'/registros/{rid}/form1-integral/conferencia-interna',
                           params={'conta_id': 'CONTA-A1'})
    assert resposta.status_code == 200
    secao = resposta.text.split('id="pontos-de-atencao"', 1)[1].split('</section>', 1)[0]
    assert 'data-regra="G"' in secao and 'Atenção prioritária' in secao
    assert 'data-regra="R6"' in secao and 'F1-11.1' in secao
    assert 'id="form-confirmar-conferencia"' in resposta.text
    assert 'id="form-devolver"' in resposta.text
