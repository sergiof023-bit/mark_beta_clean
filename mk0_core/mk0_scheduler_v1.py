"""
MK0 Scheduler v1 — Pipeline automático do Mark Zero Beta
Agora com a função run_scheduler_pipeline() exigida pelo BetaLoop v1.
"""

import os
import json
from datetime import datetime

from mk0_core.mk0_cascagrossa_v1 import run_cascagrossa
from mk0_core.mk0_semantic_analyzer_v1 import run_semantic_analyzer
from mk0_core.mk0_integrator_v1 import run_integration_plan
from mk0_core.mk0_rebuilder_v1 import run_rebuilder
from mk0_core.mk0_validator_v1 import run_validator
from mk0_core.mk0_testexecutor_v1 import run_tests
from mk0_core.mk0_autobuilder_v1 import run_autobuilder


OUTPUT_DIR = "projects/mk0_core_test/scheduler_outputs"


def run_scheduler_pipeline(project_root: str = "mk0_core") -> dict:
    """
    Executa todo o pipeline do Mark Zero Beta:
        1. CascaGrossa
        2. SemanticAnalyzer
        3. Integrator
        4. Rebuilder
        5. Validator
        6. TestExecutor
        7. AutoBuilder

    Retorna relatório completo.
    """

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    results = {}

    # 1 — CASCA GROSSA
    casc_path = os.path.join(OUTPUT_DIR, "cascagrossa_output.txt")
    casc_result = run_cascagrossa(project_root, casc_path)
    results["cascagrossa"] = casc_result

    # 2 — ANALISADOR SEMÂNTICO
    sem_path = os.path.join(OUTPUT_DIR, "semanticanalyzer_output.json")
    sem_result = run_semantic_analyzer(project_root, sem_path)
    results["semantic"] = sem_result

    # 3 — INTEGRATOR
    int_path = os.path.join(OUTPUT_DIR, "integrator_output.txt")
    int_result = run_integration_plan(project_root, int_path)
    results["integration"] = int_result

    # 4 — REBUILDER
    reb_path = os.path.join(OUTPUT_DIR, "rebuilder_output.json")
    reb_result = run_rebuilder(project_root, reb_path)
    results["rebuilder"] = reb_result

    # 5 — VALIDATOR
    val_path = os.path.join(OUTPUT_DIR, "validator_output.json")
    val_result = run_validator(project_root, val_path)
    results["validator"] = val_result

    # 6 — TESTEXECUTOR
    test_path = os.path.join(OUTPUT_DIR, "testexecutor_output.json")
    test_result = run_tests(project_root, test_path)
    results["tests"] = test_result

    # 7 — AUTOBUILDER
    auto_path = os.path.join(OUTPUT_DIR, "autobuilder_output.json")
    auto_result = run_autobuilder(project_root, auto_path)
    results["autobuilder"] = auto_result

    # Relatório final
    final_path = os.path.join(OUTPUT_DIR, "scheduler_final_report.json")
    final_report = {
        "executed_at": str(datetime.now()),
        "project_root": os.path.abspath(project_root),
        "results": results
    }

    with open(final_path, "w", encoding="utf-8") as f:
        json.dump(final_report, f, indent=4)

    return final_report


# CLI — Execução manual
if __name__ == "__main__":
    rpt = run_scheduler_pipeline("mk0_core")
    print(json.dumps(rpt, indent=4))
