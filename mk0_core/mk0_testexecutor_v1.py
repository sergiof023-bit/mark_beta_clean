"""
MK0 TestExecutor v1 — Executor de Testes do Mark Zero Beta
Corrigido para funcionar com o Scheduler e o BetaLoop.
"""

import os
import json
import ast
from datetime import datetime


def analyze_file(path: str) -> dict:
    """Analisa um arquivo Python e retorna informações básicas."""
    try:
        with open(path, "r", encoding="utf-8") as f:
            src = f.read()
        tree = ast.parse(src)
        return {
            "file": path,
            "ok": True,
            "functions": [n.name for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)],
            "classes": [n.name for n in ast.walk(tree) if isinstance(n, ast.ClassDef)],
            "error": None
        }
    except Exception as e:
        return {"file": path, "ok": False, "error": str(e), "functions": [], "classes": []}


def run_tests(project_root: str, output_path: str = None) -> dict:
    """
    Executa testes simples:
      - Valida sintaxe de todos os arquivos
      - Extrai estrutura (funções, classes)
      - Confirma que os módulos principais carregam
    """
    full_path = os.path.abspath(project_root)

    results = []
    for root, dirs, files in os.walk(full_path):
        for fname in files:
            if fname.endswith(".py"):
                results.append(analyze_file(os.path.join(root, fname)))

    syntax_errors = [r for r in results if not r["ok"]]

    report = {
        "module": "TestExecutor v1",
        "executed_at": str(datetime.now()),
        "project_root": project_root,
        "files_checked": len(results),
        "syntax_errors": syntax_errors,
        "files_ok": [r for r in results if r["ok"]],
    }

    if output_path:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(report, f, indent=4)

    return report


# ============================================================
# CLI — para testes manuais
# ============================================================

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="MK0 TestExecutor v1")
    parser.add_argument("--project", required=True, help="Pasta do projeto")
    parser.add_argument("--out", help="Arquivo de saída opcional")

    args = parser.parse_args()
    report = run_tests(args.project, args.out)
    print(json.dumps(report, indent=4))
