from pathlib import Path
import subprocess,shutil
from app.rev22_form1 import definicoes
from app.opcao_outro import eh_outro

def test_complemento_javascript_aparece_e_some():
    raiz=Path(__file__).parents[1]
    r=subprocess.run([shutil.which('node'),str(raiz/'testes/apoio_outro20c.cjs')],cwd=raiz,capture_output=True,text=True)
    assert r.returncode==0,r.stderr

def test_alternativas_outro_de_todas_as_listas_sao_codigos():
    for q in definicoes().values():
        if q.get('options'):
            for valor in q['options']:
                assert eh_outro(valor)==bool(__import__('re').match(r'^outr[oa]s?\b',valor,__import__('re').I))
    assert not eh_outro('Nenhuma identificada')
