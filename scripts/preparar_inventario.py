"""Ensaio offline: insumos privados entram por arquivo; nenhum acesso ao banco.

O resultado é uma proposta editorial, NÃO um payload liberado para carga.
Somente correspondências exatas com o catálogo entram em respostas_candidatas.
Condições, conjuntos, unidades oficiais e atos exigem conferência posterior.
"""
import argparse
import csv
import hashlib
import json
import re
import unicodedata
from pathlib import Path


DESCARTAR = frozenset({'1.1', '2.4', '2.5', '2.6', '2.7', '12.1'})
REPOSITORIO = Path(__file__).resolve().parents[1]


def normalizar(texto):
    return ' '.join(''.join(c for c in unicodedata.normalize('NFD', texto)
                           if not unicodedata.combining(c)).casefold().split())


def fora_do_git(caminho):
    caminho = Path(caminho).resolve()
    if caminho == REPOSITORIO or REPOSITORIO in caminho.parents:
        raise ValueError('Insumos e resultados restritos devem ficar fora do Git.')
    return caminho


def ler_csv(caminho):
    # csv.reader decodifica a linha, mas as células descartadas nunca entram
    # no modelo, no mapeamento, no relatório ou na saída.
    with fora_do_git(caminho).open(encoding='utf-8-sig', newline='') as arquivo:
        leitor = csv.reader(arquivo)
        cabecalho = next(leitor)
        indices = {}
        for i, coluna in enumerate(cabecalho):
            achado = re.match(r'^\s*(\d+\.\d+)\b', coluna)
            if achado and achado[1] not in DESCARTAR:
                subitem = re.search(r'\[[^\]]+\]\s*$', coluna)
                chave = achado[1] + (' ' + subitem[0].strip() if subitem else '')
                if chave in indices.values():
                    raise ValueError('Identificador duplicado no cabeçalho.')
                indices[i] = chave
        if '1.2' not in indices.values():
            raise ValueError('Coluna de nome não encontrada.')
        respostas = []
        for linha, celulas in enumerate(leitor, 2):
            if not any(c.strip() for c in celulas):
                continue
            if len(celulas) != len(cabecalho):
                raise ValueError(f'Quantidade de colunas divergente na linha {linha}.')
            respostas.append({'linha': linha, 'fonte': {
                chave: celulas[i].strip() for i, chave in indices.items()}})
    return respostas


def exigir_destino_vazio(registros, contas):
    """Contrato da futura carga. Não consulta banco nem autoriza execução."""
    if type(registros) is not int or type(contas) is not int or min(registros, contas) < 0:
        raise ValueError('Contagens do destino inválidas.')
    if registros or contas:
        raise ValueError('Carga recusada: o destino já contém Registro ou conta.')


def validar_resposta(item, valor):
    if valor is None or valor == '' or valor == []:
        return 'resposta vazia'
    tipo = item['kind']
    if tipo == 'text':
        return None if isinstance(valor, str) else 'texto esperado'
    if tipo == 'unit':
        return 'unidade depende da lista oficial do destino; não converter nome em código'
    opcoes = item.get('options', [])
    if tipo == 'single':
        return None if isinstance(valor, str) and valor in opcoes else 'alternativa sem correspondência exata'
    if tipo == 'multi':
        if not isinstance(valor, list) or any(v not in opcoes for v in valor):
            return 'alternativa múltipla sem correspondência exata'
        if len(set(valor)) != len(valor):
            return 'alternativa repetida'
        if 'A confirmar' in valor and len(valor) > 1:
            return 'A confirmar misturado com outras alternativas'
        return None
    return 'tipo de campo não reconhecido'


def montar(respostas, plano, catalogo):
    if len(respostas) != plano['total_respostas_esperado']:
        raise ValueError('Quantidade de respostas diferente da aprovada; ensaio interrompido.')
    nomes = [normalizar(r['fonte']['1.2']) for r in respostas]
    if len(set(nomes)) != len(nomes):
        raise ValueError('Resposta repetida; ensaio interrompido.')
    casos = plano['casos']
    if sorted(c['numero'] for c in casos) != list(range(1, 12)):
        raise ValueError('O plano deve conter exatamente os casos 1 a 11.')
    esperados = [normalizar(c['nome_csv']) for c in casos if c.get('nome_csv')]
    excluidos = [normalizar(n) for n in plano['excluir']]
    if len(esperados) != 10 or len(set(esperados + excluidos)) != 11 or set(nomes) != set(esperados + excluidos):
        raise ValueError('Os nomes não correspondem à lista aprovada; ensaio interrompido.')
    itens = {i['id']: i for i in catalogo['items'] if 1 <= i['block'] <= 14}
    por_nome = {normalizar(r['fonte']['1.2']): r for r in respostas}
    saida = []
    for caso in sorted(casos, key=lambda c: c['numero']):
        origem = por_nome.get(normalizar(caso.get('nome_csv', '')))
        campos = caso['campos']
        if campos.get('1.2') != caso['tipo_tabela']:
            raise ValueError('Tipo diferente do de-para.')
        if not caso.get('contexto', '').startswith('rascunho — substituir pelo texto do APA, se vier'):
            raise ValueError('Contexto sem a marca obrigatória.')
        candidatos, pendencias = {}, list(caso.get('pendencias_editoriais', []))
        for chave, valor in campos.items():
            item = itens.get(chave)
            erro = ('pergunta sem destino no catálogo atual' if item is None
                    else validar_resposta(item, valor))
            if chave.split('.')[0].isdigit() and int(chave.split('.')[0]) in caso.get('blocos_vazios', []):
                raise ValueError('Proposta preenche bloco que deve permanecer vazio.')
            if erro:
                pendencias.append({'pergunta': chave, 'motivo': erro, 'proposta': valor})
            else:
                candidatos[chave] = valor
        fonte = origem['fonte'] if origem else {}
        regras = plano.get('destinos_fonte', {})
        cobertura = {k: regras.get(k, regras.get(k.split(' ')[0])) for k in fonte}
        cobertura = {k: v for k, v in cobertura.items() if v}
        saida.append({
            'caso': caso['numero'], 'nome': caso['nome'],
            'linha_csv': origem['linha'] if origem else None,
            'tipo_tabela': caso['tipo_tabela'],
            'tipo_mensagem_APA': caso.get('tipo_mensagem_APA'),
            'divergencia_tipo': bool(caso.get('tipo_mensagem_APA') and caso['tipo_mensagem_APA'] != caso['tipo_tabela']),
            'contexto': caso['contexto'], 'respostas_candidatas': candidatos,
            'pendencias': pendencias,
            'fonte_sem_destino': {k: v for k, v in fonte.items() if v and k not in cobertura},
            'fonte_vazia': [k for k, v in fonte.items() if not v],
            'fonte_para_conferencia': fonte,
            'destinos_fonte': {k: cobertura[k] for k in fonte if k in cobertura},
            'perguntas_sem_resposta_candidata': sorted(set(itens) - set(candidatos)),
            'blocos_vazios_deliberadamente': caso.get('blocos_vazios', []),
            'anotacoes_planejadas': caso.get('anotacoes', []),
        })
    return {'modo': 'ensaio', 'carga_liberada': False, 'acesso_banco': False,
            'validacao': 'Correspondência editorial; condições e conjuntos ainda não validados pelo domínio.',
            'total_respostas_csv': len(respostas), 'total_casos': len(saida),
            'linhas_excluidas': [r['linha'] for r in respostas if normalizar(r['fonte']['1.2']) in excluidos],
            'catalogo': catalogo.get('version'), 'casos': saida}


def executar(csv_path, plano_path, catalogo_path, destino):
    csv_path, plano_path = fora_do_git(csv_path), fora_do_git(plano_path)
    destino = fora_do_git(destino)
    entradas = [csv_path, plano_path, Path(catalogo_path).resolve()]
    if destino in entradas:
        raise ValueError('Saída não pode substituir um insumo.')
    plano = json.loads(plano_path.read_text(encoding='utf-8-sig'))
    catalogo = json.loads(entradas[2].read_text(encoding='utf-8-sig'))
    resultado = montar(ler_csv(csv_path), plano, catalogo)
    # Não calcular hash da planilha bruta: nem os descartes participam da saída.
    resultado['sha256_plano'] = hashlib.sha256(plano_path.read_bytes()).hexdigest()
    resultado['sha256_catalogo'] = hashlib.sha256(entradas[2].read_bytes()).hexdigest()
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(json.dumps(resultado, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    return resultado


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--dry-run', action='store_true', required=True)
    for nome in ('csv', 'plano', 'catalogo', 'saida'):
        parser.add_argument('--' + nome, required=True, type=Path)
    args = parser.parse_args()
    try:
        resultado = executar(args.csv, args.plano, args.catalogo, args.saida)
    except (ValueError, KeyError, OSError) as exc:
        parser.exit(2, f'Ensaio recusado: {exc}\n')
    print(f"Ensaio: {resultado['total_casos']} propostas. Nenhum banco acessado. Carga não liberada.")


if __name__ == '__main__':
    main()
