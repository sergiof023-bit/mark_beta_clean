"""
MK0 Self-Consistency Guardian v1
--------------------------------
Função:
    - Verificar integridade global do projeto MK0.
    - Detectar inconsistências comuns (arquivos faltantes, imports quebrados, módulos incompletos).
    - Ativar um modo de recuperação caso algo esteja errado.

Este módulo é chamado automaticamente pelo BetaLoop no futuro.
"""

import os
import json
import importlib
from datetime import datetime
from typing import Dict, List


PROJECT_ROOT = "/home/sergio/Projetos/mark0_hippo/mk0_core"


# -----------------------------
# 1. Coleta de arquivos essenciais
# -----------------------------

ESSENTIAL_MODULES = [
    "mk0_cascagrossa_v1",
    "mk0_semantic_analyzer_v1",
    "mk0_integrator_v1",
    "mk0_rebuilder_v1",
    "mk0_validator_v1",
    "mk0_testexecutor_v1",
    "mk0_autobuilder_v1",
    "mk0_planner_v1",
    "mk0_scheduler_v1",
    "mk0_betaloop_v1",
]


# -----------------------------
# 2. Verificação de existência
# -----------------------------

def check_files() -> Dict[str, bool]:
    result = {}
    for mod in ESSENTIAL_MODULES:
        path = os.path.join(PROJECT_ROOT, f"{mod}.py")
        result[mod] = os.path.exists(path)
    return result


# -----------------------------
# 3. Verificação de imports
# -----------------------------

def check_imports() -> Dict[str, bool]:
    result = {}
    for mod in ESSENTIAL_MODULES:
        try:
            importlib.import_module(f"mk0_core.{mod}")
            result[mod] = True
        except Exception:
            result[mod] = False
    return result


# -----------------------------
# 4. Relatório consolidado
# -----------------------------

def generate_report(out_path: str = None) -> Dict[str, any]:
    files_ok = check_files()
    imports_ok = check_imports()

    report = {
        "module": "MK0 Self-Consistency Guardian v1",
        "executed_at": str(datetime.now()),
        "file_status": files_ok,
        "import_status": imports_ok,
        "all_files_ok": all(files_ok.values()),
        "all_imports_ok": all(imports_ok.values()),
    }

    # Se solicitado: salvar relatório
    if out_path:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            json.dump(report, f, indent=4)

    return report


# -----------------------------
# 5. CLI
# -----------------------------

def main():
    import argparse
    parser = argparse.ArgumentParser(description="MK0 Self-Consistency Guardian v1")
    parser.add_argument("--report", type=str, default=None,
                        help="Salvar relatório em um caminho específico")
    args = parser.parse_args()

    rep = generate_report(args.report)
    print(json.dumps(rep, indent=4))


if __name__ == "__main__":
    main()
