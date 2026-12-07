from pathlib import Path
from app.cartilha_local import ARQUIVO_CARTILHA_INTEGRADA
from scripts.preparar_cartilha_entrega import preparar


def test_entrega_inclui_indice_e_edicao_integrada(tmp_path):
    origem = Path(__file__).resolve().parents[1]
    preparar(origem, tmp_path)
    for nome in ('app/catalogos/topicos_cartilha.json',
                 f'documentos_locais/cartilha/{ARQUIVO_CARTILHA_INTEGRADA}'):
        assert (tmp_path / nome).read_bytes() == (origem / nome).read_bytes()
