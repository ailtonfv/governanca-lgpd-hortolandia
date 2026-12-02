from pathlib import Path
import subprocess
import shutil

def test_aviso_saida_compara_valores_e_nao_eventos():
    raiz=Path(__file__).parents[1]
    node=shutil.which('node')
    assert node, 'Node necessário para conferir o JavaScript.'
    resultado=subprocess.run([node,str(raiz/'testes/apoio_saida_rev22_form1_20c.cjs')],cwd=raiz,capture_output=True,text=True)
    assert resultado.returncode==0,resultado.stderr
