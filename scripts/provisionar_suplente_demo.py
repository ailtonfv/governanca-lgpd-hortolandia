"""Provisiona o APA suplente de Esporte e Lazer por plano privado, sem alterar Registros."""

import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import re
import sys
from types import SimpleNamespace
from zoneinfo import ZoneInfo

from sqlalchemy import or_, select, text
from sqlalchemy.orm import Session

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scripts.provisionar_contas_demo import (
    BASE, OPERACAO, ler_plano_base, retrato_registros, validar_backup,
)
from app.comandos import abrir_comando, fechar_comando
from app.continuidade_apa import _designacao_apa, apa_em_exercicio, conferente_da_apresentacao
from app.eventos import registrar_auditoria
from app.modelos import Conta, Designacao, Pessoa, Registro, Unidade, ConferenciaInternaForm1Integral


UNIDADE = "SEC-ESP"
PAPEL = "responsavel_registro"
TIPO_APA = "suplente"
CODIGO_REGISTRO = "LGPD-2026-00003"


def ler_plano(caminho):
    caminho, plano, data = ler_plano_base(caminho, "apa_suplente_demo", {"pessoa"})
    pessoa = plano["pessoa"]
    if (not isinstance(pessoa, dict) or set(pessoa) != {"nome", "matricula"}
            or not isinstance(pessoa["nome"], str)
            or not 0 < len(pessoa["nome"]) <= 100 or pessoa["nome"] != pessoa["nome"].strip()
            or not isinstance(pessoa["matricula"], str)
            or not re.fullmatch(r"[0-9]{1,10}", pessoa["matricula"])):
        raise ValueError("Informe apenas o nome e a matrícula funcional autorizados.")
    return caminho, plano, data


def provisionar(motor, plano, data):
    if motor.dialect.name != "postgresql" or motor.url.database != BASE:
        raise ValueError("Destino recusado. Use somente a base nominal da demonstração.")
    matricula = plano["pessoa"]["matricula"]
    agora = datetime.now(timezone.utc)
    if data > agora.astimezone(ZoneInfo("America/Sao_Paulo")).date():
        raise ValueError("A autorização tem data futura.")

    with Session(motor) as sessao, sessao.begin():
        if sessao.scalar(text("SELECT current_database()")) != BASE:
            raise ValueError("Destino recusado.")
        sessao.execute(text("SELECT pg_advisory_xact_lock(hashtext(:operacao))"),
                       {"operacao": OPERACAO})
        antes = retrato_registros(sessao)
        registro = sessao.scalar(select(Registro).where(Registro.codigo_lgpd == CODIGO_REGISTRO))
        unidade = sessao.get(Unidade, UNIDADE)
        titular = apa_em_exercicio(sessao, UNIDADE, agora)
        if (not registro or registro.unidade_principal_atual_id != UNIDADE
                or not unidade or not unidade.ativa or not titular
                or titular["modalidade"] != "titular"):
            raise ValueError("Registro, unidade ou APA titular fora do escopo previsto.")
        if _designacao_apa(sessao, UNIDADE, TIPO_APA):
            raise ValueError("Já existe APA suplente ativo nesta unidade.")
        if sessao.get(Conta, matricula) or sessao.scalar(select(Pessoa.id).where(
                or_(Pessoa.id == matricula, Pessoa.matricula == matricula))):
            raise ValueError("A matrícula já pertence a uma pessoa ou conta.")

        dados = {"pessoa_id": matricula, "papel": PAPEL, "tipo_apa": TIPO_APA,
                 "unidade": UNIDADE, "autorizacao": plano["autorizacao"]}
        comando, repeticao = abrir_comando(sessao, plano["referencia"] + "-SUPLENTE",
                                          OPERACAO, dados, "sistema", OPERACAO)
        if repeticao is not None:
            raise ValueError("Já existe um comando com essa referência.")
        sessao.add(Pessoa(id=matricula, matricula=matricula, nome=plano["pessoa"]["nome"], ativa=True))
        sessao.flush()
        sessao.add(Conta(id=matricula, pessoa_id=matricula, ativa=True))
        sessao.add(Designacao(pessoa_id=matricula, unidade_id=UNIDADE, papel=PAPEL,
                              tipo_apa=TIPO_APA, ativa=True, vigente_de=agora,
                              fundamento_administrativo=plano["autorizacao"]))
        sessao.flush()
        apresentacao_hipotetica = SimpleNamespace(solicitada_por_id=titular["titular_id"])
        if conferente_da_apresentacao(sessao, registro, apresentacao_hipotetica) != matricula:
            raise ValueError("A regra de segregação não reconheceu o suplente.")
        real = sessao.get(ConferenciaInternaForm1Integral, registro.id)
        registrar_auditoria(sessao, OPERACAO, "sistema", OPERACAO, dados, comando_id=comando.id)
        fechar_comando(comando, {"permitido": True, "papel": PAPEL, "tipo_apa": TIPO_APA})
        if retrato_registros(sessao) != antes:
            raise ValueError("Os Registros foram modificados. Operação revertida.")
        return {"registros_preservados": 11, "apresentacao": real.situacao if real else None,
                "reconhecido_como_conferente": conferente_da_apresentacao(sessao, registro, real) == matricula}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plano", required=True, type=Path)
    parser.add_argument("--backup", required=True, type=Path)
    args = parser.parse_args()
    caminho, plano, data = ler_plano(args.plano)
    validar_backup(args.backup, caminho.parent.parent)
    from app.banco import motor
    print(json.dumps(provisionar(motor, plano, data), ensure_ascii=False))


if __name__ == "__main__":
    main()
