from pathlib import Path
import subprocess,shutil

def test_caixa_cresce_sem_alterar_resposta():
    raiz=Path(__file__).parents[1]
    r=subprocess.run([shutil.which('node'),str(raiz/'testes/apoio_textareas20c.cjs')],cwd=raiz,capture_output=True,text=True)
    assert r.returncode==0,r.stderr
