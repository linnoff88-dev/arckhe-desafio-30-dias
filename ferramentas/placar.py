#!/usr/bin/env python3
"""Placar do Desafio 30 dias: lê a planilha de acompanhamento e mostra onde você está.

Uso:
    python3 ferramentas/placar.py planilha/acompanhamento.csv
    python3 ferramentas/placar.py --teste

Só biblioteca padrão do Python 3. Não manda nada para a internet.
"""
import argparse
import csv
import io
import sys

COLUNAS = ["dia", "tarefa", "feito", "contatos", "conversas", "observacoes"]
SEMANAS = [("Semana 1", 1, 7), ("Semana 2", 8, 14), ("Semana 3", 15, 21), ("Semana 4", 22, 30)]
META_CONTATOS = 20
META_CONVERSAS = 8
MARCOS = [
    (7, "20 convites enviados"),
    (14, "1 problema escolhido e convite para o piloto"),
    (16, "linha de base (antes) medida"),
    (18, "piloto entregue"),
    (23, "depois medido"),
    (24, "depoimento e permissão pedidos"),
    (25, "estudo de caso escrito"),
    (29, "1a proposta paga enviada"),
]
SIM = {"sim", "s", "x", "1", "feito", "ok", "true", "yes", "si", "sí", "✓", "✅"}


def numero(valor, dia, coluna):
    valor = (valor or "").strip()
    if not valor:
        return 0
    try:
        n = int(valor)
    except ValueError:
        raise SystemExit(f"Dia {dia}: '{valor}' na coluna {coluna} não é um número inteiro.")
    if n < 0:
        raise SystemExit(f"Dia {dia}: número negativo na coluna {coluna}.")
    return n


def ler(arquivo):
    texto = arquivo.read().lstrip("﻿")  # o Excel às vezes grava uma marca invisível no início
    primeira = texto.splitlines()[0] if texto else ""
    separador = ";" if primeira.count(";") > primeira.count(",") else ","  # Excel em português costuma usar ;
    leitor = csv.DictReader(io.StringIO(texto), delimiter=separador)
    if [c.strip() for c in (leitor.fieldnames or [])] != COLUNAS:
        raise SystemExit("Cabeçalho esperado: " + ",".join(COLUNAS))
    linhas = {}
    for linha in leitor:
        try:
            dia = int(linha["dia"])
        except (TypeError, ValueError):
            raise SystemExit(f"Linha com dia inválido: {linha.get('dia')!r}")
        if not 1 <= dia <= 30:
            raise SystemExit(f"Dia fora de 1 a 30: {dia}")
        linhas[dia] = {
            "feito": (linha["feito"] or "").strip().lower() in SIM,
            "contatos": numero(linha["contatos"], dia, "contatos"),
            "conversas": numero(linha["conversas"], dia, "conversas"),
        }
    faltam = [d for d in range(1, 31) if d not in linhas]
    if faltam:
        raise SystemExit("Faltam os dias: " + ", ".join(map(str, faltam)))
    return linhas


def placar(linhas):
    r = {"semanas": [], "feitos": 0}
    for nome, ini, fim in SEMANAS:
        total = fim - ini + 1
        feitos = sum(1 for d in range(ini, fim + 1) if linhas[d]["feito"])
        r["semanas"].append((nome, ini, fim, feitos, total))
        r["feitos"] += feitos
    r["contatos"] = sum(l["contatos"] for l in linhas.values())
    r["conversas"] = sum(l["conversas"] for l in linhas.values())
    r["marcos"] = [(d, txt, linhas[d]["feito"]) for d, txt in MARCOS]
    return r


def imprimir(r):
    print("PLACAR — Desafio 30 dias")
    print(f"Dias feitos: {r['feitos']} de 30")
    for nome, ini, fim, feitos, total in r["semanas"]:
        print(f"  {nome} (dias {ini}-{fim}): {feitos} de {total}")
    ok = lambda atual, meta: "✅" if atual >= meta else "…"
    print(f"Convites enviados (contatos): {r['contatos']} de {META_CONTATOS} {ok(r['contatos'], META_CONTATOS)}")
    print(f"Conversas de descoberta: {r['conversas']} de {META_CONVERSAS} {ok(r['conversas'], META_CONVERSAS)}")
    print("Marcos:")
    for dia, txt, feito in r["marcos"]:
        print(f"  {'✅' if feito else '⬜'} dia {dia}: {txt}")
    proximo = next((f"dia {d}: {t}" for d, t, f in r["marcos"] if not f), None)
    print("Próximo marco: " + (proximo if proximo else "todos feitos. Hora dos próximos 30 dias."))


def teste():
    cab = ",".join(COLUNAS) + "\n"
    vazia = cab + "".join(f"{d},tarefa {d},,,,\n" for d in range(1, 31))
    r = placar(ler(io.StringIO(vazia)))
    assert r["feitos"] == 0 and r["contatos"] == 0 and r["conversas"] == 0
    assert [s[4] for s in r["semanas"]] == [7, 7, 7, 9]

    linhas = []
    for d in range(1, 31):
        feito = "sim" if d <= 16 else ""
        contatos = {5: 7, 6: 7, 7: 6}.get(d, "")
        conversas = {9: 2, 10: 1, 11: 2, 12: 1, 13: 2}.get(d, "")
        linhas.append(f'{d},"tarefa, com vírgula {d}",{feito},{contatos},{conversas},')
    r = placar(ler(io.StringIO(cab + "\n".join(linhas) + "\n")))
    assert r["feitos"] == 16, r["feitos"]
    assert r["contatos"] == 20 and r["conversas"] == 8
    assert [s[3] for s in r["semanas"]] == [7, 7, 2, 0]
    assert [f for _, _, f in r["marcos"]] == [True, True, True, False, False, False, False, False]

    # o mesmo conteúdo salvo pelo Excel em português: ponto e vírgula e marca invisível no início
    excel = "﻿" + cab.replace(",", ";") + "\n".join(
        ";".join(next(csv.reader([l]))) for l in linhas) + "\n"
    r2 = placar(ler(io.StringIO(excel)))
    assert (r2["feitos"], r2["contatos"], r2["conversas"]) == (16, 20, 8)
    # e gravado na codificação antiga do Windows (sem UTF-8)
    r3 = placar(ler(io.StringIO(decodificar(excel.lstrip("﻿").encode("cp1252")))))
    assert (r3["feitos"], r3["contatos"], r3["conversas"]) == (16, 20, 8)

    for ruim, msg in [
        ("dia,tarefa\n1,x\n", "cabeçalho"),
        (cab + "".join(f"{d},t,,,,\n" for d in range(1, 30)), "dia faltando"),
        (cab + "".join(f"{d},t,,{'abc' if d == 3 else ''},,\n" for d in range(1, 31)), "número inválido"),
    ]:
        try:
            ler(io.StringIO(ruim))
        except SystemExit:
            pass
        else:
            raise AssertionError("deveria recusar: " + msg)
    print("OK: 4 grupos de testes passaram (vazia, preenchida, salva pelo Excel com ponto e vírgula e na codificação do Windows, entradas inválidas).")


def main():
    p = argparse.ArgumentParser(description="Placar do Desafio 30 dias.")
    p.add_argument("planilha", nargs="?", help="caminho do acompanhamento.csv")
    p.add_argument("--teste", action="store_true", help="roda os testes")
    a = p.parse_args()
    if a.teste:
        teste()
        return
    if not a.planilha:
        p.error("informe o caminho da planilha ou use --teste")
    try:
        with open(a.planilha, "rb") as f:
            dados = f.read()
    except OSError as e:
        raise SystemExit(f"Não consegui abrir a planilha: {e}")
    imprimir(placar(ler(io.StringIO(decodificar(dados)))))


def decodificar(dados):
    """UTF-8 (o padrão) ou, se falhar, a codificação antiga do Windows que o Excel às vezes usa."""
    try:
        return dados.decode("utf-8")
    except UnicodeDecodeError:
        return dados.decode("cp1252", errors="replace")


if __name__ == "__main__":
    main()
