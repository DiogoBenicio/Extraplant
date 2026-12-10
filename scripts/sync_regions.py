#!/usr/bin/env python3
"""Gera explant-web/regions.js a partir de proj-lambda/regions.json (fonte única do catálogo).

Uso:
    python3 scripts/sync_regions.py          # regenera explant-web/regions.js
    python3 scripts/sync_regions.py --check  # sai com código 1 se a cópia estiver desatualizada
"""
import difflib
import json
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
FONTE = RAIZ / "proj-lambda" / "regions.json"
DESTINO = RAIZ / "explant-web" / "regions.js"


def gerar():
    regioes = json.loads(FONTE.read_text(encoding="utf-8"))
    linhas = [
        "// ARQUIVO GERADO por scripts/sync_regions.py a partir de proj-lambda/regions.json.",
        "// Não edite à mão: altere o JSON e rode `python3 scripts/sync_regions.py`.",
        "const regions = [",
    ]
    for r in regioes:
        item = {"id": r["id"], "name": r["nome"], "soil": r["solo"]}
        linhas.append("  " + json.dumps(item, ensure_ascii=False) + ",")
    linhas.append("];")
    return "\n".join(linhas) + "\n"


def main(argv):
    esperado = gerar()
    if "--check" in argv:
        atual = DESTINO.read_text(encoding="utf-8") if DESTINO.exists() else ""
        if atual == esperado:
            print(f"OK: {DESTINO.relative_to(RAIZ)} está sincronizado com {FONTE.relative_to(RAIZ)}")
            return 0
        print(f"ERRO: {DESTINO.relative_to(RAIZ)} está desatualizado em relação a {FONTE.relative_to(RAIZ)}.")
        print("Rode `python3 scripts/sync_regions.py` para regenerar. Divergência:")
        sys.stdout.writelines(difflib.unified_diff(
            atual.splitlines(keepends=True), esperado.splitlines(keepends=True),
            fromfile="versionado", tofile="gerado"))
        return 1
    DESTINO.write_text(esperado, encoding="utf-8")
    total = len(json.loads(FONTE.read_text(encoding="utf-8")))
    print(f"Gerado {DESTINO.relative_to(RAIZ)} ({total} regiões)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
