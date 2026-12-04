"""Copia a edição privada validada para uma NOVA entrega, sem iniciar servidor."""
from pathlib import Path
from hashlib import sha256
import shutil
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from app.ajudas_cartilha_form1 import ARQUIVO_CARTILHA, SHA256_CARTILHA


def preparar(origem, destino):
    origem, destino = Path(origem), Path(destino)
    relativo = Path('documentos_locais/cartilha') / ARQUIVO_CARTILHA
    arquivo = origem / relativo
    if not arquivo.is_file() or sha256(arquivo.read_bytes()).hexdigest() != SHA256_CARTILHA:
        raise ValueError('Cartilha da origem ausente ou diferente da edição aprovada.')
    alvo = destino / relativo
    if alvo.exists():
        if sha256(alvo.read_bytes()).hexdigest() != SHA256_CARTILHA:
            raise ValueError('Destino já tem outra Cartilha; não foi sobrescrita.')
    else:
        alvo.parent.mkdir(parents=True,exist_ok=True)
        shutil.copy2(arquivo,alvo)
    from app import cartilha_local
    anterior = cartilha_local.CAMINHO_CARTILHA
    try:
        cartilha_local.CAMINHO_CARTILHA=alvo
        from app.ajudas_cartilha_form1 import topico_do_bloco
        secoes=cartilha_local.secoes_cartilha_disponiveis()
        if not all(topico_do_bloco(b,secoes) for b in range(1,15)):
            raise ValueError('A Cartilha não oferece os 14 destinos esperados.')
    finally:
        cartilha_local.CAMINHO_CARTILHA=anterior
    # A edição integrada depende também do índice local dos tópicos.
    from app import cartilha_topicos
    relativos = [Path('documentos_locais/cartilha') / cartilha_local.ARQUIVO_CARTILHA_INTEGRADA,
                 Path('app/catalogos/topicos_cartilha.json')]
    doc_origem = origem / relativos[0]
    if sha256(doc_origem.read_bytes()).hexdigest() != cartilha_local.SHA256_CARTILHA_INTEGRADA:
        raise ValueError('Edição integrada diferente da aprovada.')
    caminhos_anteriores = (cartilha_topicos.CAMINHO_TOPICOS, cartilha_local.CAMINHO_CARTILHA_INTEGRADA)
    try:
        cartilha_topicos.CAMINHO_TOPICOS = origem / relativos[1]
        cartilha_local.CAMINHO_CARTILHA_INTEGRADA = doc_origem
        topicos = cartilha_topicos.catalogo_topicos()
        destinos = cartilha_topicos.destinos_integrados(topicos)
        if not topicos or any(k not in destinos for k, t in topicos.items() if not t.get('retirado')):
            raise ValueError('Índice ou destinos da Cartilha integrada incompletos.')
        for relativo in relativos:
            fonte, alvo_integrado = origem / relativo, destino / relativo
            if alvo_integrado.exists() and alvo_integrado.read_bytes() != fonte.read_bytes():
                raise ValueError('Destino tem outro arquivo da Cartilha; não foi sobrescrito.')
        for relativo in relativos:
            fonte, alvo_integrado = origem / relativo, destino / relativo
            alvo_integrado.parent.mkdir(parents=True, exist_ok=True)
            if not alvo_integrado.exists():
                shutil.copy2(fonte, alvo_integrado)
    finally:
        cartilha_topicos.CAMINHO_TOPICOS, cartilha_local.CAMINHO_CARTILHA_INTEGRADA = caminhos_anteriores
    return alvo


if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('origem');p.add_argument('destino')
    args=p.parse_args()
    preparar(args.origem,args.destino)
    print('Cartilhas locais conferidas: edições, índice e destinos disponíveis. Nenhum servidor iniciado.')
