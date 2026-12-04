"""Provisiona exclusivamente DPO e AAL da demonstração, por plano privado."""

import argparse
from datetime import date, datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
import re
import sys
from uuid import uuid4
from zoneinfo import ZoneInfo


BASE = "lgpd_demo_1512"
TAREFA = "contas_percurso_demo"
OPERACAO = "provisionar_conta_demo"
PAPEIS = {
    "dpo": ("UNID-NORTE", "governanca_protecao_dados"),
    "aal": ("SEC-ESP", "aal_form2"),
}
TABELAS_REGISTROS = (
    "registro", "atribuicao_form1_integral", "rascunho_form1_integral",
    "conferencia_interna_form1_integral", "historico_conferencia_form1_integral",
    "versao_form1_integral", "participacao_form2", "identidade_forms34", "evento",
)
INVENTARIO = re.compile(r"invent[aá]rio|plano[_-]carga|carga[_-]invent", re.I)


def ler_plano_base(caminho, tipo, campos):
    caminho = caminho.resolve(strict=True)
    pasta = caminho.parent
    if any(INVENTARIO.search(p) for p in caminho.parts) or any(
        INVENTARIO.search(p.name) for p in pasta.iterdir()
    ):
        raise ValueError("Caminho contém material da carga do Inventário.")
    if pasta.name != "dados_demo" or caminho.name != "contas_percurso.json":
        raise ValueError("Use o arquivo contas_percurso.json em uma pasta privada dados_demo.")
    if any((p / ".git").exists() for p in (pasta, *pasta.parents)):
        raise ValueError("O plano deve ficar fora do Git.")
    plano = json.loads(caminho.read_text(encoding="utf-8-sig"))
    if set(plano) != {"tipo", "referencia", "data", "autorizacao"} | campos or plano["tipo"] != tipo:
        raise ValueError("Este script aceita somente planos de provisionamento de contas.")
    if not re.fullmatch(r"LOTE[0-9]{1,3}[A-Z]-[0-9]{8}", plano["referencia"]):
        raise ValueError("Informe uma referência administrativa da demonstração.")
    data = date.fromisoformat(plano["data"])
    if plano["referencia"].rsplit("-", 1)[1] != data.strftime("%Y%m%d"):
        raise ValueError("Data e referência administrativa divergentes.")
    if not isinstance(plano["autorizacao"], str) or not 0 < len(plano["autorizacao"].strip()) <= 250:
        raise ValueError("Informe o fundamento da autorização.")
    return caminho, plano, data


def ler_plano(caminho):
    caminho, plano, data = ler_plano_base(caminho, TAREFA, {"pessoas"})
    if not isinstance(plano["pessoas"], dict) or set(plano["pessoas"]) != set(PAPEIS):
        raise ValueError("Informe exatamente uma pessoa para cada papel previsto.")
    for pessoa in plano["pessoas"].values():
        if set(pessoa) != {"nome", "matricula", "lotacao", "cargo", "email"}:
            raise ValueError("Campos não autorizados no cadastro.")
        if not all(isinstance(v, str) and v and v == v.strip() for v in pessoa.values()):
            raise ValueError("Há campo de cadastro vazio ou inválido.")
        if not re.fullmatch(r"[0-9]{1,10}", pessoa["matricula"]):
            raise ValueError("A matrícula deve ter de 1 a 10 dígitos.")
        if len(pessoa["nome"]) > 100 or not re.fullmatch(r"[^@\s]+@hortolandia\.sp\.gov\.br", pessoa["email"]):
            raise ValueError("Nome ou e-mail institucional inválido.")
    if len({p["matricula"] for p in plano["pessoas"].values()}) != len(PAPEIS):
        raise ValueError("DPO e AAL exigem pessoas distintas.")
    return caminho, plano, data


def validar_backup(caminho, pasta_entrega):
    caminho = caminho.resolve(strict=True)
    if caminho.parent != pasta_entrega or not caminho.name.startswith(f"{BASE}_antes_"):
        raise ValueError("Informe o backup prévio da base no diretório da entrega.")
    with caminho.open("rb") as arquivo:
        if arquivo.read(5) != b"PGDMP" or caminho.stat().st_size < 1024:
            raise ValueError("O arquivo não é um backup PostgreSQL no formato custom.")


def retrato_registros(sessao):
    from sqlalchemy import text

    retrato = []
    for tabela in TABELAS_REGISTROS:
        linhas = sessao.execute(text(
            f"SELECT to_jsonb(t)::text AS linha FROM {tabela} AS t ORDER BY linha"
        )).scalars()
        digest = sha256()
        total = 0
        for linha in linhas:
            digest.update(linha.encode("utf-8") + b"\n")
            total += 1
        retrato.append((tabela, total, digest.hexdigest()))
    if retrato[0][1] != 11:
        raise ValueError("O destino precisa conter os 11 Registros da demonstração.")
    return sha256(json.dumps(retrato).encode("utf-8")).hexdigest()


def conferir_perfis(sessao, plano):
    from sqlalchemy import select
    from app.fila_form2 import unidades
    from app.modelos import Conta, Pessoa

    contas = sessao.execute(select(Conta, Pessoa).join(Pessoa).where(
        Conta.ativa.is_(True), Pessoa.ativa.is_(True))).all()
    esperadas = {p["matricula"] for p in plano["pessoas"].values()}
    encontrados = {}
    dpos = []
    for conta, pessoa in contas:
        unidades_dpo = unidades(sessao, pessoa.id, PAPEIS["dpo"][1])
        if unidades_dpo:
            dpos.append(conta.id)
        if conta.id in esperadas:
            papel = next(k for k, p in plano["pessoas"].items() if conta.id == p["matricula"])
            unidade, codigo = PAPEIS[papel]
            dados = plano["pessoas"][papel]
            if pessoa.matricula == dados["matricula"] and pessoa.nome == dados["nome"]:
                encontrados[papel] = unidade in unidades(sessao, pessoa.id, codigo)
    return dict(contas_ativas=len(contas), perfis=encontrados,
                dpo_exclusivo=dpos == [plano["pessoas"]["dpo"]["matricula"]])


def provisionar(motor, plano, data, *, aplicar):
    from sqlalchemy import select, text
    from sqlalchemy.orm import Session
    from app.comandos import abrir_comando, fechar_comando
    from app.eventos import registrar_auditoria
    from app.fila_form2 import unidades
    from app.modelos import Conta, Designacao, DesignacaoEncarregado, Pessoa, Unidade

    if motor.dialect.name != "postgresql" or motor.url.database != BASE:
        raise ValueError("Destino recusado. Este provisionador é exclusivo da base nominal da demo.")
    with Session(motor) as sessao, sessao.begin():
        if not aplicar:
            sessao.execute(text("SET TRANSACTION ISOLATION LEVEL REPEATABLE READ, READ ONLY"))
        if sessao.scalar(text("SELECT current_database()")) != BASE:
            raise ValueError("A conexão não aponta para a demonstração autorizada.")
        if aplicar:
            sessao.execute(text("SELECT pg_advisory_xact_lock(hashtext(:operacao))"),
                           {"operacao": OPERACAO})
        antes = retrato_registros(sessao)
        if not aplicar:
            return {"registros": antes, **conferir_perfis(sessao, plano)}

        agora = datetime.now(timezone.utc)
        fuso = ZoneInfo("America/Sao_Paulo")
        if data > agora.astimezone(fuso).date():
            raise ValueError("A autorização tem data futura.")
        existentes = conferir_perfis(sessao, plano)
        if existentes["contas_ativas"] != 6 or existentes["perfis"]:
            raise ValueError("O provisionamento exige as seis contas originais e nenhuma conta do plano.")
        if sessao.scalar(select(DesignacaoEncarregado.id).where(
                (DesignacaoEncarregado.fim.is_(None)) | (DesignacaoEncarregado.fim > agora)).limit(1)):
            raise ValueError("Há designação atual ou futura de Encarregado. Nenhuma alteração foi feita.")
        if any(unidades(sessao, p, PAPEIS["dpo"][1]) for p in sessao.scalars(
                select(Pessoa.id).where(Pessoa.ativa.is_(True)))):
            raise ValueError("Já existe Encarregado habilitado.")
        for papel, (uid, codigo) in PAPEIS.items():
            dados = plano["pessoas"][papel]
            unidade = sessao.get(Unidade, uid)
            if not unidade or not unidade.ativa:
                raise ValueError("Unidade de exercício indisponível.")
            matricula = dados["matricula"]
            if sessao.get(Conta, matricula) or sessao.scalar(
                    select(Pessoa.id).where(Pessoa.matricula == matricula)):
                raise ValueError("Já existe uma pessoa ou conta com a matrícula informada.")
            comando_id = f"{plano['referencia']}-{papel.upper()}"
            comando, repeticao = abrir_comando(sessao, comando_id, OPERACAO,
                                                {"papel": codigo, "unidade": uid, "pessoa": dados,
                                                 "autorizacao": plano["autorizacao"]},
                                                "sistema", OPERACAO)
            if repeticao is not None:
                raise ValueError("Esta autorização já foi processada.")
            pid = "PESSOA-DEM-" + uuid4().hex
            sessao.add(Pessoa(id=pid, nome=dados["nome"], matricula=matricula, ativa=True))
            sessao.flush()
            sessao.add_all([Conta(id=matricula, pessoa_id=pid, ativa=True),
                           Designacao(pessoa_id=pid, unidade_id=uid, papel=codigo,
                                      ativa=True, vigente_de=agora,
                                      fundamento_administrativo=plano["autorizacao"])])
            if papel == "dpo":
                sessao.add(DesignacaoEncarregado(
                    pessoa_id=pid, ato_tipo="Decisão para a demonstração", ato_numero=plano["referencia"],
                    ato_data=datetime(data.year, data.month, data.day, tzinfo=fuso), inicio=agora,
                    email_institucional=dados["email"],
                ))
            sessao.flush()
            registrar_auditoria(sessao, OPERACAO, "sistema", OPERACAO,
                                {"pessoa_id": pid, "unidade_id": uid, "papel": codigo,
                                 "motivo_autorizacao": plano["autorizacao"]},
                                comando_id=comando.id)
            fechar_comando(comando, {"permitido": True, "papel": codigo, "unidade": uid})
        resultado = conferir_perfis(sessao, plano)
        if resultado != {"contas_ativas": 8, "perfis": {"dpo": True, "aal": True}, "dpo_exclusivo": True}:
            raise ValueError("A conferência das habilitações não passou. Operação revertida.")
        if retrato_registros(sessao) != antes:
            raise ValueError("Os Registros divergiram do retrato inicial. Operação revertida.")
        return {"registros": antes, **resultado}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plano", type=Path, required=True)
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
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from app.banco import motor
    print(json.dumps(provisionar(motor, plano, data, aplicar=args.aplicar), ensure_ascii=False))


if __name__ == "__main__":
    main()
