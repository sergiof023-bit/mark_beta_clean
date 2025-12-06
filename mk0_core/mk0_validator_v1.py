"""
MK0 Validator v1 — Validador Estrutural do Mark Zero Beta
Corrigido para ser compatível com o Scheduler e BetaLoop.
"""

import os
import json
import ast
from datetime import datetime


def validate_file(path: str) -> dict:
    """Valida a sintaxe de um arquivo Python usando AST."""
    try:
        with open(path, "r", encoding="utf-8") as f:
            src = f.read()
        ast.parse(src)
        return {"file": path, "ok": True, "error": None}
    except Exception as e:
        return {"file": path, "ok": False, "error": str(e)}


def validate_project(project_root: str) -> dict:
    """Valida toda a pasta indicada."""
    full_path = os.path.abspath(project_root)

    results = []
    for root, dirs, files in os.walk(full_path):
        for fname in files:
            if fname.endswith(".py"):
                fpath = os.path.join(root, fname)
                results.append(validate_file(fpath))

    errors = [r for r in results if not r["ok"]]

    return {
        "ok": len(errors) == 0,
        "errors": errors,
        "files_checked": len(results),
        "files_with_errors": [e["file"] for e in errors],
    }


# ============================================================
# ✅ Função oficial esperada pelo Scheduler e pelo BetaLoop
# ============================================================

def run_validator(project_root: str, output_path: str = None) -> dict:
    """Executa a validação completa do projeto e salva relatório."""
    report = validate_project(project_root)

    result = {
        "module": "Validator v1",
        "executed_at": str(datetime.now()),
        "project_root": project_root,
        "report": report,
    }

    if output_path:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(result, f, indent=4)

    return result


# ============================================================
# CLI (para testes manuais)
# ============================================================

if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="MK0 Validator v1")
    parser.add_argument("--project", required=True, help="Pasta raiz do projeto")
    parser.add_argument("--out", help="Arquivo de saída opcional")

    args = parser.parse_args()

    result = run_validator(args.project, args.out)
    print(json.dumps(result, indent=4))
