"""Acrescenta habilitações do FORM 4, sem alterar os Registros da demo."""

import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import re
import sys
from types import SimpleNamespace
from zoneinfo import ZoneInfo

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scripts.provisionar_contas_demo import (
    BASE, OPERACAO, ler_plano_base, retrato_registros, validar_backup,
)

FUNCOES = {
    "verificador": ("SEC-TI", "demo34_verificador"),
    "secretario": ("SEC-ESP", "demo34_secretario"),
}
CARGO_ID = "CARGO-SEC-ESP"
CARGO_NOME = "Secretário(a) Municipal de Esporte e Lazer"


def ler_plano(caminho):
    caminho, plano, data = ler_plano_base(
        caminho, "funcoes_forms34_demo", {"registro", "verificador"})
    pessoa = plano["verificador"]
    if not re.fullmatch(r"LGPD-[0-9]{4}-[0-9]{5}", plano["registro"]):
        raise ValueError("Informe o código do Registro para conferir a independência.")
    if set(pessoa) != {"nome", "matricula"} or not isinstance(pessoa["nome"], str) \
            or not 0 < len(pessoa["nome"].strip()) <= 100 \
            or not re.fullmatch(r"[0-9]{1,10}", pessoa["matricula"]):
        raise ValueError("Identificação inválida da conta existente.")
    return caminho, plano, data


def verificador(sessao, referencia, plano):
    from sqlalchemy import select
    from app.fila_form2 import unidades
    from app.fluxo_forms34 import estado
    from app.modelos import IdentidadeForms34
    from app.permissoes_forms34 import contexto

    previsto = plano["verificador"]
    pessoa, papeis, _ = contexto(sessao, previsto["matricula"], referencia)
    if pessoa.nome != previsto["nome"] or pessoa.matricula != previsto["matricula"]:
        raise ValueError("A conta existente não corresponde à pessoa autorizada.")
    if "SEC-TI" not in unidades(sessao, pessoa.id, "responsavel_registro"):
        raise ValueError("A conta não possui vínculo vigente de APA na TI.")
    if papeis.intersection({"executor_unidade", "dpo", "relator"}):
        raise ValueError("A pessoa possui papel incompatível com a verificação deste caso.")
    for oid in sessao.scalars(select(IdentidadeForms34.id).where(
            IdentidadeForms34.registro_id == referencia.registro_id)):
        if (estado(sessao, oid).get("execucao") or {}).get("pessoa_id") == pessoa.id:
            raise ValueError("A pessoa já registrou execução neste caso.")
    return pessoa, "verificador" in papeis


def secretario(sessao, referencia, _plano):
    from sqlalchemy import or_, select
    from app.modelos import Conta, Pessoa
    from app.permissoes_forms34 import contexto

    conta = sessao.get(Conta, CARGO_ID)
    pessoas = sessao.scalars(select(Pessoa).where(
        or_(Pessoa.id == CARGO_ID, Pessoa.matricula == CARGO_ID))).all()
    if not conta and not pessoas:
        return None, False
    if (not conta or len(pessoas) != 1 or conta.pessoa_id != CARGO_ID
            or pessoas[0].id != CARGO_ID or pessoas[0].matricula != CARGO_ID
            or pessoas[0].nome != CARGO_NOME):
        raise ValueError("Identificador de cargo em uso por um cadastro divergente.")
    pessoa, papeis, _ = contexto(sessao, CARGO_ID, referencia)
    if papeis != {"secretario", "leitor_unidade"}:
        raise ValueError("A conta por cargo precisa ter exclusivamente o papel previsto.")
    return pessoa, True


def provisionar(motor, plano, data, papel, *, aplicar):
    from sqlalchemy import select, text
    from sqlalchemy.orm import Session
    from app.comandos import abrir_comando, fechar_comando
    from app.eventos import registrar_auditoria
    from app.modelos import Conta, Designacao, Pessoa, Registro, Unidade

    uid, codigo = FUNCOES[papel]
    conferir = verificador if papel == "verificador" else secretario
    if motor.dialect.name != "postgresql" or motor.url.database != BASE:
        raise ValueError("Destino recusado. Use somente a base nominal da demonstração.")
    with Session(motor) as sessao, sessao.begin():
        if not aplicar:
            sessao.execute(text("SET TRANSACTION ISOLATION LEVEL REPEATABLE READ, READ ONLY"))
        if sessao.scalar(text("SELECT current_database()")) != BASE:
            raise ValueError("Destino recusado.")
        if aplicar:
            sessao.execute(text("SELECT pg_advisory_xact_lock(hashtext(:operacao))"),
                           {"operacao": OPERACAO})
        antes = retrato_registros(sessao)
        reg = sessao.scalar(select(Registro).where(Registro.codigo_lgpd == plano["registro"]))
        unidade = sessao.get(Unidade, uid)
        if not reg or reg.unidade_principal_atual_id != "SEC-ESP" or not unidade or not unidade.ativa:
            raise ValueError("O Registro ou a unidade não corresponde ao escopo autorizado.")
        referencia = SimpleNamespace(registro_id=reg.id, form=4)
        pessoa, habilitado = conferir(sessao, referencia, plano)
        if not aplicar:
            return {"registros": antes, "papel": papel, "habilitado": habilitado}
        agora = datetime.now(timezone.utc)
        if data > agora.astimezone(ZoneInfo("America/Sao_Paulo")).date() or habilitado:
            raise ValueError("Autorização futura ou designação já vigente.")
        if pessoa and sessao.scalar(select(Designacao.id).where(
                Designacao.pessoa_id == pessoa.id, Designacao.unidade_id == uid,
                Designacao.papel == codigo)):
            raise ValueError("Já há uma designação. Nenhum vínculo existente foi alterado.")
        comando, repeticao = abrir_comando(
            sessao, f"{plano['referencia']}-{papel.upper()}", OPERACAO,
            {"pessoa_id": pessoa.id if pessoa else CARGO_ID, "papel": codigo, "unidade": uid,
             "autorizacao": plano["autorizacao"]}, "sistema", OPERACAO)
        if repeticao is not None:
            raise ValueError("Já existe um comando com essa referência.")
        if pessoa is None:
            pessoa = Pessoa(id=CARGO_ID, nome=CARGO_NOME, matricula=CARGO_ID, ativa=True)
            sessao.add(pessoa)
            sessao.flush()
            sessao.add(Conta(id=CARGO_ID, pessoa_id=CARGO_ID, ativa=True))
        sessao.add(Designacao(pessoa_id=pessoa.id, unidade_id=uid, papel=codigo,
                              ativa=True, vigente_de=agora,
                              fundamento_administrativo=plano["autorizacao"]))
        sessao.flush()
        if not conferir(sessao, referencia, plano)[1]:
            raise ValueError("A habilitação esperada não foi reconhecida.")
        registrar_auditoria(sessao, OPERACAO, "sistema", OPERACAO,
                            {"pessoa_id": pessoa.id, "unidade_id": uid, "papel": codigo,
                             "motivo_autorizacao": plano["autorizacao"]}, comando_id=comando.id)
        fechar_comando(comando, {"permitido": True, "papel": codigo, "unidade": uid})
        if retrato_registros(sessao) != antes:
            raise ValueError("Os Registros mudaram. Operação revertida.")
        return {"registros": antes, "papel": papel, "habilitado": True}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plano", required=True, type=Path)
    parser.add_argument("--papel", required=True, choices=FUNCOES)
    parser.add_argument("--backup", type=Path)
    modo = parser.add_mutually_exclusive_group(required=True)
    modo.add_argument("--aplicar", action="store_true")
    modo.add_argument("--conferir", action="store_true")
    args = parser.parse_args()
    caminho, plano, data = ler_plano(args.plano)
    if args.aplicar:
        if not args.backup:
            parser.error("--aplicar exige --backup")
        validar_backup(args.backup, caminho.parent.parent)
    from app.banco import motor
    saida = provisionar(motor, plano, data, args.papel, aplicar=args.aplicar)
    print(json.dumps(saida, ensure_ascii=False))


if __name__ == "__main__":
    main()
