"""Executar diretamente com unittest: não carrega conftest nem conecta banco."""
import csv
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

SPEC = importlib.util.spec_from_file_location('preparo', Path(__file__).resolve().parents[1] / 'scripts/preparar_inventario.py')
preparo = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(preparo)


class EnsaioTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.pasta = Path(self.tmp.name)
        self.csv = self.pasta / 'origem.csv'
        with self.csv.open('w', encoding='utf-8', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['1.2 Nome', '2.7 CPF', '12.1 Senha', '3.3 Coleta', '99.1 Sem destino'])
            for n in range(1, 12):
                writer.writerow([f'Exemplo sintético {n}', 'CPF-DESCARTADO', 'SENHA-DESCARTADA', '', 'fato sintético'])
        self.plano = {'total_respostas_esperado': 11, 'excluir': ['Exemplo sintético 11'], 'casos': [
            {'numero': n, 'nome': f'Caso sintético {n}',
             'nome_csv': f'Exemplo sintético {n}' if n <= 10 else '',
             'tipo_tabela': 'Serviço', 'tipo_mensagem_APA': 'Atividade' if n == 1 else 'Serviço',
             'contexto': 'rascunho — substituir pelo texto do APA, se vier\nContexto sintético.',
             'campos': {'1.2': 'Serviço', '1.3': 'Objeto sintético'}} for n in range(1, 12)]}
        self.catalogo = {'items': [
            {'id': '1.2', 'block': 1, 'kind': 'single', 'options': ['Serviço', 'Atividade']},
            {'id': '1.3', 'block': 1, 'kind': 'text'},
            {'id': '5.1', 'block': 5, 'kind': 'multi', 'options': ['Categoria sintética', 'A confirmar']}]}

    def montar(self):
        return preparo.montar(preparo.ler_csv(self.csv), self.plano, self.catalogo)

    def test_descarta_antes_de_mapear_sem_vazar(self):
        texto = json.dumps(self.montar())
        self.assertNotIn('CPF-DESCARTADO', texto)
        self.assertNotIn('SENHA-DESCARTADA', texto)

    def test_ordem_por_nome_nao_por_linha(self):
        respostas = preparo.ler_csv(self.csv)[::-1]
        resultado = preparo.montar(respostas, self.plano, self.catalogo)
        self.assertEqual(resultado['casos'][7]['linha_csv'], 9)
        self.assertEqual(resultado['linhas_excluidas'], [12])
        self.assertIsNone(resultado['casos'][10]['linha_csv'])

    def test_quantidade_extra_interrompe(self):
        r = preparo.ler_csv(self.csv)
        with self.assertRaisesRegex(ValueError, 'Quantidade'):
            preparo.montar(r + [r[0]], self.plano, self.catalogo)

    def test_nome_repetido_interrompe(self):
        r = preparo.ler_csv(self.csv)
        r[1]['fonte']['1.2'] = r[0]['fonte']['1.2']
        with self.assertRaisesRegex(ValueError, 'repetida'):
            preparo.montar(r, self.plano, self.catalogo)

    def test_nome_inesperado_interrompe(self):
        self.plano['casos'][0]['nome_csv'] = 'Outro caso sintético'
        with self.assertRaisesRegex(ValueError, 'nomes'):
            self.montar()

    def test_tipo_divergente_reportado_sem_troca(self):
        caso = self.montar()['casos'][0]
        self.assertTrue(caso['divergencia_tipo'])
        self.assertEqual(caso['respostas_candidatas']['1.2'], 'Serviço')

    def test_matriz_de_origem_preserva_cada_subitem(self):
        self.csv.write_text('1.2 Nome,11.1 [Cenário A],11.1 [Cenário B]\nSintético,Alta,Baixa\n', encoding='utf-8')
        fonte = preparo.ler_csv(self.csv)[0]['fonte']
        self.assertEqual(fonte['11.1 [Cenário A]'], 'Alta')
        self.assertEqual(fonte['11.1 [Cenário B]'], 'Baixa')

    def test_coluna_repetida_sem_subitem_recusada(self):
        self.csv.write_text('1.2 Nome,3.3 Coleta,3.3 Coleta\nSintético,A,B\n', encoding='utf-8')
        with self.assertRaisesRegex(ValueError, 'duplicado'):
            preparo.ler_csv(self.csv)

    def test_tipo_nao_pode_mudar(self):
        self.plano['casos'][0]['campos']['1.2'] = 'Atividade'
        with self.assertRaisesRegex(ValueError, 'Tipo'):
            self.montar()

    def test_alternativa_desconhecida_nao_vira_resposta(self):
        self.plano['casos'][0]['campos']['5.1'] = ['Inventada']
        caso = self.montar()['casos'][0]
        self.assertNotIn('5.1', caso['respostas_candidatas'])
        self.assertIn('sem correspondência', caso['pendencias'][0]['motivo'])

    def test_pergunta_sem_destino_e_vazios_reportados(self):
        self.plano['casos'][0]['campos']['99.9'] = 'fato'
        caso = self.montar()['casos'][0]
        self.assertIn('99.1', caso['fonte_sem_destino'])
        self.assertIn('3.3', caso['fonte_vazia'])
        self.assertIn('5.1', caso['perguntas_sem_resposta_candidata'])
        self.assertEqual(caso['pendencias'][0]['motivo'], 'pergunta sem destino no catálogo atual')

    def test_condicao_e_unidade_nao_sao_inventadas(self):
        self.assertIsNotNone(preparo.validar_resposta({'kind': 'unit'}, 'Unidade fictícia'))
        self.assertFalse(self.montar()['carga_liberada'])
        self.assertFalse(self.montar()['acesso_banco'])

    def test_a_confirmar_sozinho(self):
        item = self.catalogo['items'][2]
        self.assertIsNone(preparo.validar_resposta(item, ['A confirmar']))
        self.assertIsNotNone(preparo.validar_resposta(item, ['A confirmar', 'Categoria sintética']))

    def test_blocos_preservados_vazios(self):
        self.plano['casos'][9]['blocos_vazios'] = [7, 8, 9, 10, 11, 12, 13, 14]
        self.plano['casos'][9]['campos']['14.1'] = 'Sim'
        with self.assertRaisesRegex(ValueError, 'permanecer vazio'):
            self.montar()

    def test_destino_com_qualquer_conta_ou_registro_recusa(self):
        for contagens in [(1, 0), (0, 1), (1, 1), (-1, 0), (None, 0)]:
            with self.subTest(contagens=contagens), self.assertRaises(ValueError):
                preparo.exigir_destino_vazio(*contagens)
        preparo.exigir_destino_vazio(0, 0)

    def test_insumos_e_saida_no_git_recusados(self):
        with patch.object(preparo, 'REPOSITORIO', self.pasta), self.assertRaisesRegex(ValueError, 'fora do Git'):
            preparo.ler_csv(self.csv)

    def test_ensaio_repetivel_sem_alterar_insumos(self):
        plano, catalogo, saida = [self.pasta / nome for nome in ['plano.json', 'catalogo.json', 'saida.json']]
        plano.write_text(json.dumps(self.plano), encoding='utf-8')
        catalogo.write_text(json.dumps(self.catalogo), encoding='utf-8')
        antes = self.csv.read_bytes()
        preparo.executar(self.csv, plano, catalogo, saida)
        primeiro = saida.read_bytes()
        preparo.executar(self.csv, plano, catalogo, saida)
        self.assertEqual(primeiro, saida.read_bytes())
        self.assertEqual(antes, self.csv.read_bytes())
        with self.assertRaisesRegex(ValueError, 'substituir'):
            preparo.executar(self.csv, plano, catalogo, plano)


if __name__ == '__main__':
    unittest.main()
