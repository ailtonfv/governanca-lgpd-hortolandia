from pathlib import Path
from scripts.preparar_cartilha_entrega import preparar


def test_entrega_inclui_indice_e_edicao_integrada(tmp_path):
    origem = Path(__file__).resolve().parents[1]
    preparar(origem, tmp_path)
    for nome in ('app/catalogos/topicos_cartilha.json',
                 'documentos_locais/cartilha/CARTILHA_LGPD_REV30_24_CANDIDATA_2026-11-27.docx'):
        assert (tmp_path / nome).read_bytes() == (origem / nome).read_bytes()
