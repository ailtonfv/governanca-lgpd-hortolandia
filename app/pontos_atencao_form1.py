"""Orientações calculadas por leitura do FORM 1 REV22."""

import re

from app.opcao_outro import selecionou_outro
from app.rev22_form1 import LACRE, LACRES_HISTORICOS, ativa, definicoes


ATENCAO = 'Atenção'
PRIORITARIA = 'Atenção prioritária'
CONTAS_EXTERNAS = {'NUVEM_CONTA_PESSOAL_SERVIDOR', 'NUVEM_CONTA_GRATUITA_SETOR'}
SEM_CONTROLE_FISICO = 'Documentos ou prontuários ficam em armários, estantes ou arquivos sem controle de acesso físico aparente'
IMAGEM_VIDEO_VOZ = {'Fotografia ou imagem', 'Vídeo', 'Voz ou áudio'}


def catalogo_nao_reconhecido(conteudo):
    if 'revisao_22' not in conteudo:
        return False
    lacre = (conteudo['revisao_22'] or {}).get('catalogo_sha256')
    return not isinstance(lacre, str) or lacre not in LACRES_HISTORICOS | {LACRE}


def _catalogo_dos_pontos(conteudo):
    if conteudo and 'revisao_22' in conteudo and not catalogo_nao_reconhecido(conteudo):
        return definicoes(conteudo['revisao_22']['catalogo_sha256'])
    return None


def pendencias(conteudo, catalogo=None):
    """Lista instâncias ativas e editáveis sem resposta ou complemento exigido."""
    if catalogo is None:
        catalogo = _catalogo_dos_pontos(conteudo)
    if catalogo is None:
        return []
    respostas = conteudo.get('respostas', {})
    complementos = conteudo.get('complementos', {})
    conjuntos = conteudo.get('conjuntos_rev22', {})
    faltantes = []
    for chave, pergunta in catalogo.items():
        bloco = pergunta['block']
        if bloco == 0:
            continue
        repetida = bloco in (3, 10) and chave != f'{bloco}.1'
        linhas = (conjuntos.get(str(bloco)) or [{}]) if repetida else [
            {'respostas': respostas, 'complementos': complementos}
        ]
        for indice, linha in enumerate(linhas, 1):
            locais = linha.get('respostas', {})
            if not ativa(chave, {**respostas, **locais}, catalogo=catalogo):
                continue
            valor = locais.get(chave)
            complemento = linha.get('complementos', {}).get(chave) or ''
            if valor in (None, []) or isinstance(valor, str) and not valor.strip():
                motivo = 'Sem resposta'
            elif selecionou_outro(valor) and not complemento.strip():
                motivo = 'Complemento de “Outro” sem resposta'
            else:
                continue
            faltantes.append({'codigo': f'F1-{chave}', 'pergunta': pergunta['question'],
                              'conjunto': indice if repetida else None, 'motivo': motivo})
    return faltantes


def aviso_pendencias(faltantes):
    if not faltantes:
        return ''
    n = len(faltantes)
    inicio = '1 pergunta do levantamento está' if n == 1 else f'{n} perguntas do levantamento estão'
    return (f'{inicio} sem resposta. Sem essas informações, alguns pontos de atenção podem não aparecer. '
            'Se a informação não estiver disponível agora, marque “A confirmar”.')


def ponto(codigo, titulo, texto, chaves, prioridade=False, faltantes=()):
    return {'codigo': codigo, 'titulo': titulo, 'texto': texto, 'chaves': chaves,
            'nivel': PRIORITARIA if prioridade else ATENCAO, 'faltantes': faltantes}


def _rotulo_sensivel_curto(rotulo):
    curto = re.sub(r' \([^()]*\)', '', rotulo, count=1)
    return curto[:1].lower() + curto[1:] if curto[1:2].islower() else curto


def pontos_do_form1(conteudo, *, incluir_pendencias=True):
    catalogo = _catalogo_dos_pontos(conteudo)
    if catalogo is None:
        return []
    respostas = conteudo.get('respostas', {})
    categorias = catalogo['5.1']
    sensiveis = [
        categorias['option_labels'].get(codigo, codigo)
        for codigo in categorias['options']
        if codigo in (respostas.get('5.1') or [])
        and categorias['option_attributes'].get(codigo, {}).get('sensivel')
    ]
    menor = bool({'Crianças', 'Adolescentes'}.intersection(respostas.get('4.1.1') or []))
    guarda = set(respostas.get('11.1') or [])
    exposicao = respostas.get('13.1') or []
    conjuntos10 = conteudo.get('conjuntos_rev22', {}).get('10', [])
    divulga = any(
        r.get('10.8') == 'Sim'
        and IMAGEM_VIDEO_VOZ.intersection(r.get('10.4') or [])
        for conjunto in conjuntos10 if (r := conjunto.get('respostas', {}))
    )

    pontos = []
    if sensiveis:
        texto = (f'Este serviço trata dados pessoais sensíveis ({"; ".join(_rotulo_sensivel_curto(rotulo) for rotulo in sensiveis)}). '
                 'A LGPD protege esses dados com cuidado redobrado (art. 5º, II, e art. 11). '
                 'Vale conferir se cada informação pedida é mesmo necessária e quem tem acesso a ela.')
        if menor:
            texto += ' Envolve crianças ou adolescentes, que a LGPD protege de forma especial (art. 14).'
        pontos.append(ponto('G', 'Dados pessoais sensíveis', texto,
                            ('CART-07', 'CART-24') if menor else ('CART-07',), menor))
    if guarda & CONTAS_EXTERNAS:
        pontos.append(ponto('R2', 'Conta pessoal ou gratuita',
            'Os dados deste serviço ficam numa conta pessoal ou gratuita, fora do controle da Prefeitura. '
            'Se a pessoa que acessa sair ou perder a senha, a Secretaria pode perder os dados. '
            'Caminho sugerido: migrar para uma caixa ou pasta institucional.', ('CART-53',), bool(sensiveis)))
    if respostas.get('WPP.1') in ('Pessoal', 'Ambos'):
        pontos.append(ponto('R3', 'WhatsApp pessoal',
            'O serviço usa WhatsApp em número ou aparelho pessoal. As conversas e os arquivos ficam no telefone '
            'de quem atende, fora do arquivo da Prefeitura. Caminho sugerido: usar canal institucional e transferir '
            'o que for necessário para o ambiente da Prefeitura.', ('CART-32',)))
    if ('Papel ou documento físico' in guarda and 'Nenhuma das situações acima' not in exposicao
            and (not exposicao or SEM_CONTROLE_FISICO in exposicao)):
        pontos.append(ponto('R4', 'Acesso a documentos em papel',
            'Há documentos em papel com dados pessoais, e o levantamento não mostra controle de acesso aos armários. '
            'Armário com a chave na porta equivale a armário aberto. Vale conferir, espaço por espaço, onde fica a '
            'chave e quem tem acesso.', ('CART-41',)))
    if divulga:
        pontos.append(ponto('R5', 'Divulgação de imagem, vídeo ou voz',
            'O serviço divulga imagem, vídeo ou voz de pessoas. Vale conferir se as pessoas foram informadas e, '
            'no caso de crianças e adolescentes, se há autorização do responsável.', ('CART-23',), menor))
    faltantes = pendencias(conteudo, catalogo) if incluir_pendencias else []
    if faltantes:
        pontos.append(ponto('R6', 'Perguntas sem resposta', aviso_pendencias(faltantes),
                            ('CART-19',), faltantes=faltantes))
    return pontos

def contagem_pontos_de_risco(conteudo):
    pontos = pontos_do_form1(conteudo, incluir_pendencias=False)
    prioritarios = sum(ponto['nivel'] == PRIORITARIA for ponto in pontos)
    return {'prioritarios': prioritarios, 'atencao': len(pontos) - prioritarios} if pontos else None
