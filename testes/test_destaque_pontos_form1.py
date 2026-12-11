from copy import deepcopy
from html import unescape
import re

from app.main import app
from app.modelos import RascunhoForm1Integral
from app.rascunho_form1_integral import _lacre
from app.rev22_form1 import adotar
from testes.apoio_entrada import ClienteAposApresentacao
from testes.test_conferencia_interna_form1_integral_8ac import _preparar


def _registro(sessao, prefixo, respostas, conjuntos=None):
    registro = _preparar(sessao, prefixo)
    rid = registro['registro_id']
    rascunho = sessao.get(RascunhoForm1Integral, rid)
    assert adotar(sessao, comando_id=f'{prefixo}-REV22', conta_id='CONTA-G1', registro_id=rid,
                  versao_lida=rascunho.versao_rascunho, confirmar=True)['permitido']
    conteudo = deepcopy(rascunho.conteudo)
    conteudo['respostas'].update(respostas)
    conteudo['conjuntos_rev22'].update(conjuntos or {})
    rascunho.conteudo = conteudo
    rascunho.lacre_conteudo = _lacre(conteudo)
    sessao.commit()
    return rid


def test_cores_e_rotulos_dos_pontos_inclusive_r6(sessao):
    rid = _registro(sessao, 'CORES', {'5.1': ['Dados genéticos'], '4.1.1': ['Crianças']})
    resposta = ClienteAposApresentacao(app).get(f'/registros/{rid}', params={'conta_id': 'CONTA-A1'})

    assert resposta.status_code == 200
    assert 'data-regra="G" class="quadro-ponto-atencao ponto-prioritario"' in resposta.text
    assert 'class="selo-ponto-atencao">Atenção prioritária</strong>' in resposta.text
    assert 'data-regra="R6" class="quadro-ponto-atencao ponto-atencao"' in resposta.text
    assert 'class="selo-ponto-atencao">Atenção</strong>' in resposta.text

def test_faixa_do_painel_conta_risco_sem_r6(sessao):
    com_risco = _registro(sessao, 'PAINEL-RISCO', {
        '5.1': ['Dados genéticos'], '4.1.1': ['Crianças'],
        '11.1': ['NUVEM_CONTA_PESSOAL_SERVIDOR', 'Papel ou documento físico'],
    })
    resposta = ClienteAposApresentacao(app).get('/painel', params={
        'conta_id': 'CONTA-A1', 'secretaria_id': 'UNID-NORTE',
    })

    assert resposta.status_code == 200
    cartao = resposta.text.split(f'id="cartao-registro-{com_risco}"', 1)[1].split('</article>', 1)[0]
    assert 'class="faixa-pontos-atencao ponto-prioritario"' in cartao
    assert '<span class="selo-contagem-pontos selo-contagem-prioritaria">2 de atenção prioritária</span>' in cartao
    assert '<span class="selo-contagem-pontos selo-contagem-atencao">1 de atenção</span>' in cartao
    assert re.search(r'<p><strong>Etapa atual:</strong>.*?</p>\s*<p><strong>Responsável pela próxima etapa:</strong>', cartao, re.S)
    assert f'/registros/{com_risco}?conta_id=CONTA-A1#pontos-de-atencao' in unescape(cartao)


def test_painel_sem_faixa_quando_so_r6(sessao):
    so_r6 = _registro(sessao, 'PAINEL-R6', {})
    resposta = ClienteAposApresentacao(app).get('/painel', params={
        'conta_id': 'CONTA-A1', 'secretaria_id': 'UNID-NORTE',
    })

    assert resposta.status_code == 200
    sem_faixa = resposta.text.split(f'id="cartao-registro-{so_r6}"', 1)[1].split('</article>', 1)[0]
    assert 'faixa-pontos-atencao' not in sem_faixa

def test_faixa_no_topo_do_form1_aponta_ao_registro(sessao):
    rid = _registro(sessao, 'FORM1-FAIXA', {'11.1': ['NUVEM_CONTA_GRATUITA_SETOR']})
    resposta = ClienteAposApresentacao(app).get(f'/registros/{rid}/form1-rev22', params={
        'conta_id': 'CONTA-G1', 'bloco': 11,
    })

    assert resposta.status_code == 200
    assert 'class="faixa-pontos-atencao ponto-atencao"' in resposta.text
    assert f'/registros/{rid}?conta_id=CONTA-G1#pontos-de-atencao' in unescape(resposta.text)
    assert '<span class="selo-contagem-pontos selo-contagem-atencao">1 de atenção</span>' in resposta.text
    assert 'selo-contagem-prioritaria' not in resposta.text
    assert re.search(r'<p><strong>Registro:</strong>[^<]+</p>\s*<p><strong>Servidor em sessão:</strong>', resposta.text)
    assert resposta.text.index('faixa-pontos-atencao') < resposta.text.index('regua-navegacao-blocos')

def test_registro_mostra_rotulos_curtos_links_separados_e_diagrama_recolhido(sessao):
    from app.atividade_form1 import atividade_form1
    from app.rev22_form1 import definicoes, salvar

    categorias = definicoes()['5.1']['options']
    codigo_deficiencia = next(codigo for codigo in categorias if codigo.startswith('Deficiência'))
    rid = _registro(sessao, 'G-ROTULOS', {
        '5.1': ['Dados de saúde', codigo_deficiencia], '4.1.1': ['Crianças'],
    })
    rascunho = sessao.get(RascunhoForm1Integral, rid)
    assert salvar(sessao, comando_id='G-ROTULOS-SALVAR', conta_id='CONTA-G1', registro_id=rid, bloco=4,
                  respostas={'4.1.1': ['Crianças']}, versao_lida=rascunho.versao_rascunho)['permitido']
    sessao.commit()
    assert atividade_form1(sessao, rid)['iniciado']
    cliente = ClienteAposApresentacao(app, client=('127.0.0.1', 50000))
    resposta = cliente.get(f'/registros/{rid}', params={'conta_id': 'CONTA-G1'})

    assert resposta.status_code == 200
    assert re.search(r'<p><strong>Servidor em sessão:</strong>.*?</p>\s*<p><strong>Secretaria responsável:</strong>', resposta.text, re.S)
    assert '(dados de saúde; deficiência ou TEA)' in resposta.text
    assert re.search(r'data-cartilha-chave="CART-07".*?</li>\s*<li><a[^>]+data-cartilha-chave="CART-24"',
                     resposta.text, re.S)
    assert re.search(r'<details[^>]*id="diagrama-conferencia-apa"[^>]*>\s*<summary>Como funciona a conferência pelo APA</summary>', resposta.text)
    diagrama, restante = resposta.text.split('id="diagrama-conferencia-apa"', 1)[1].split('</details>', 1)
    assert 'open' not in diagrama.split('>', 1)[0]
    assert 'Analisa a versão apresentada e decide.' in diagrama
    assert 'O ARP pode apresentar' in restante
    assert 'Apresentar ao APA para conferência</button>' in restante

def test_painel_e_registro_usam_inicio_do_preenchimento_mesmo_apos_outro_salvamento(sessao, monkeypatch):
    from datetime import datetime, timezone
    from types import SimpleNamespace
    from app.atividade_form1 import atividade_form1
    from app.consultas_interface import carregar_painel, carregar_registro
    from app.rev22_form1 import salvar

    rid = _registro(sessao, 'DATAS', {})
    rascunho = sessao.get(RascunhoForm1Integral, rid)
    for n in range(1, 3):
        assert salvar(sessao, comando_id=f'DATAS-SALVAR-{n}', conta_id='CONTA-G1', registro_id=rid,
                      bloco=4, respostas={'4.1.1': ['Crianças']},
                      versao_lida=rascunho.versao_rascunho)['permitido']
    sessao.commit()
    atividade = atividade_form1(sessao, rid)
    inicio = datetime(2026, 11, 18, tzinfo=timezone.utc)
    ultimo = datetime(2026, 11, 20, tzinfo=timezone.utc)
    atividade['primeiro'] = SimpleNamespace(ocorrido_em=inicio)
    atividade['ultimo'] = SimpleNamespace(ocorrido_em=ultimo)
    monkeypatch.setattr('app.atividade_form1.atividade_form1', lambda *_: atividade)

    painel = carregar_painel(sessao, 'CONTA-A1')
    _, registro = carregar_registro(sessao, 'CONTA-A1', rid)

    cartao = next(item for item in painel['registros'] if item['id'] == rid)
    assert cartao['fluxo_conferencia']['desde'] == inicio
    assert registro['etapa_atual']['desde'] == inicio
    assert registro['form1_integral']['fluxo_conferencia']['ultima_atividade'][0] == ultimo
    assert registro['form1_integral']['rascunho']['versao'] != registro['form1_integral']['fluxo_conferencia']['salvamentos']
