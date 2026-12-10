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
