"""Formatação exclusiva da demonstração; nunca altera Pessoa ou eventos."""
import os
import re
from jinja2 import pass_context
from markupsafe import Markup


def dados_reais_demonstracao():
    """Somente apresentação; usa o nome da base já configurado no ambiente."""
    return os.getenv('BANCO_NOME') == 'lgpd_demo_1512'


def aviso_demonstracao(padrao='Ambiente de demonstração — utilize exclusivamente dados fictícios.'):
    if dados_reais_demonstracao():
        return 'Demonstração com dados reais de processos da Prefeitura. Nenhum dado de munícipe.'
    return padrao


def configurar_ambiente_demonstrativo(paginas):
    paginas.env.globals['metadado_identidade_demo'] = metadado_identidade_demo
    paginas.env.globals['dados_reais_demonstracao'] = dados_reais_demonstracao
    paginas.env.globals['aviso_demonstracao'] = aviso_demonstracao


def metadado_identidade_demo(identidade, campo):
    if campo == '0.1':
        return identidade_demonstrativa(identidade['nome']) if dados_reais_demonstracao() else identidade['nome']
    if not dados_reais_demonstracao():
        return 'Cadastro funcional autorizado indisponível nesta demonstração.'
    if campo == '0.3':
        return 'não informado'
    papeis = {'responsavel_registro': 'APA', 'preenchedor': 'ARP', 'aal_form2': 'AAL'}
    vinculos = identidade.get('designacoes', [])
    for codigo, rotulo in papeis.items():
        unidades = sorted({v['unidade'] for v in vinculos if v['papel'] == codigo})
        if unidades:
            return rotulo + ' — ' + ', '.join(unidades)
    return 'Papel não informado'


def identidade_demonstrativa(nome):
    if not nome:
        return nome
    texto = str(nome).strip()
    if dados_reais_demonstracao():
        return re.sub(r"\s*\(fict[ií]ci[oa]\)$", "", texto, flags=re.I).strip()
    return texto if re.search(r'\(fict[ií]ci[oa]\)', texto, re.I) else texto + ' (fictício)'


def nomes_em_texto(valor):
    # Compatibilidade com mensagens e nomes históricos da massa demonstrativa.
    if not isinstance(valor, str) or isinstance(valor, Markup):
        return valor
    return re.sub(r'\bServidor (?:Alfa|Beta|Gama|Delta|Épsilon|Epsilon|Zeta|Eta)\b(?! \(fictício\))',
                  lambda m: identidade_demonstrativa(m[0]), valor)


@pass_context
def sessao_cabecalho(contexto):
    """Resolve a conta explícita desta página para a faixa compartilhada."""
    from sqlalchemy.orm import Session
    from app.banco import motor
    from app.consultas_interface import _identidade, papeis_em_sessao

    request = contexto.get('request')
    conta = contexto.get('conta_id') or request.query_params.get('conta_id')
    if not conta:
        return None
    with Session(motor) as sessao:
        identidade = _identidade(sessao, conta, vinculos_vigentes=True)
        if not identidade:
            return None
        papel = contexto.get('papel_principal34')
        if not papel or papel == 'Consulta':
            papeis = papeis_em_sessao(sessao, conta, identidade=identidade).split(' · ')
            dpo = 'Encarregado de Dados (DPO)'
            papel = dpo if dpo in papeis else papeis[0]
        return {'nome': identidade['nome'], 'papel': papel}


def papel_principal_forms34(papeis):
    rotulos = (
        ('dpo', 'Encarregado de Dados (DPO)'), ('aal', 'AAL'),
        ('secretario', 'Secretário(a)'), ('gabinete', 'Gabinete do Prefeito'),
        ('relator', 'Relator do Comitê'), ('verificador', 'Verificador do Comitê'),
        ('secretaria', 'Secretaria'), ('executor_unidade', 'Executor habilitado'),
    )
    return next((rotulo for papel, rotulo in rotulos if papel in papeis), 'Consulta')


def configurar_identidade(paginas):
    configurar_ambiente_demonstrativo(paginas)
    from app.identificacao_registro import identificar
    paginas.env.globals['identificar_registro']=identificar
    paginas.env.globals['sessao_cabecalho'] = sessao_cabecalho
    from app.obrigatoriedade_forms import metadado_pergunta
    paginas.env.globals['metadado_r17'] = metadado_pergunta
    from app.apresentacao_atos34 import data_br
    paginas.env.filters['data_br'] = data_br
    paginas.env.filters['identidade_demonstrativa'] = identidade_demonstrativa
    paginas.env.finalize = nomes_em_texto
