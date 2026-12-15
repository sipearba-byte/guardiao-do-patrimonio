#!/usr/bin/env python3
"""Verifica um pacote de património antes de o entregar.

Uso: python3 verificar_pacote.py pacote.md

Diz que itens da tabela não têm grau de fiabilidade (doc, sec, oral, pop,
lenda, nc), quantas palavras tem a história de 1 minuto do «Museum in a
Suitcase» (aviso acima de 150) e quantos [confirmar: …] faltam.
Sai com 1 se houver itens sem grau ou a história for longa. Só biblioteca padrão.
"""
import re
import sys

GRAUS = re.compile(r"\b(doc|sec|oral|pop|lenda|nc)\b", re.I)
LIMITE = 150


def _celulas(linha):
    return [c.strip() for c in linha.strip().strip("|").split("|")]


def itens_sem_grau(texto):
    faltam, cab = [], None
    for linha in texto.splitlines():
        if not linha.strip().startswith("|"):
            cab = None
            continue
        cel = _celulas(linha)
        if cab is None:
            low = [c.lower() for c in cel]
            cab = low if "grau" in low else False
            continue
        if not cab or set("".join(cel)) <= set("-: "):
            continue
        g, n = cab.index("grau"), next((cab.index(k) for k in ("nome", "item") if k in cab), 1)
        if not any(cel) or (n < len(cel) and not cel[n]):
            continue
        if g >= len(cel) or not GRAUS.search(cel[g]):
            faltam.append(cel[n] if n < len(cel) else linha.strip())
    return faltam


def historia(texto):
    m = re.search(r"^#+\s*Museum in a Suitcase.*?$(.*?)(?=^#)", texto + "\n#", re.S | re.M | re.I)
    if not m:
        return 0
    bloco = m.group(1)
    h = re.search(r"Hist[óo]ria[^:\n]*:(.*)", bloco, re.S | re.I)
    return len(re.findall(r"[\w'’-]+", h.group(1))) if h else 0


def verificar(texto):
    n = historia(texto)
    return {"sem_grau": itens_sem_grau(texto), "historia_palavras": n,
            "historia_longa": n > LIMITE, "por_confirmar": len(re.findall(r"\[confirmar", texto, re.I))}


def main(argv):
    if len(argv) != 1:
        print(__doc__)
        return 2
    r = verificar(open(argv[0], encoding="utf-8").read())
    if r["sem_grau"]:
        print(f"Itens sem grau de fiabilidade ({len(r['sem_grau'])}):")
        for i in r["sem_grau"]:
            print(f"  - {i}")
    else:
        print("Todos os itens da tabela têm grau de fiabilidade.")
    if r["historia_palavras"]:
        aviso = f" — passa de {LIMITE}: corta para caber em 1 minuto" if r["historia_longa"] else ""
        print(f"História de 1 minuto: {r['historia_palavras']} palavras{aviso}")
    print(f"Por confirmar: {r['por_confirmar']}")
    return 1 if r["sem_grau"] or r["historia_longa"] else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
