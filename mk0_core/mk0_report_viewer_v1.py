import os
import json
from datetime import datetime

ROOT = "/home/sergio/Projetos/mark0_hippo"
OUT_BASE = f"{ROOT}/projects/mk0_core_test"

REPORT_LOCATIONS = {
    "scheduler": f"{OUT_BASE}/scheduler_outputs/scheduler_final_report.json",
    "cascagrossa": f"{OUT_BASE}/scheduler_outputs/cascagrossa_output.txt",
    "semantic": f"{OUT_BASE}/scheduler_outputs/semanticanalyzer_output.txt",
    "integrator": f"{OUT_BASE}/scheduler_outputs/integrator_output.txt",
    "rebuilder": f"{OUT_BASE}/scheduler_outputs/rebuilder_output.txt",
    "validator": f"{OUT_BASE}/scheduler_outputs/validator_output.txt",
    "testexecutor": f"{OUT_BASE}/scheduler_outputs/testexecutor_output.txt",
    "autobuilder": f"{OUT_BASE}/scheduler_outputs/autobuilder_output.txt",

    "betaloop": f"{OUT_BASE}/betaloop_outputs/betaloop_cycle.json",
    "betaloop_scheduler": f"{OUT_BASE}/betaloop_outputs/scheduler_cycle.json",
    "betaloop_rebuilder": f"{OUT_BASE}/betaloop_outputs/rebuilder_cycle.json",
    "betaloop_validator": f"{OUT_BASE}/betaloop_outputs/validator_cycle.json",
    "betaloop_tests": f"{OUT_BASE}/betaloop_outputs/tests_cycle.json",
    "betaloop_autobuilder": f"{OUT_BASE}/betaloop_outputs/autobuilder_cycle.json",

    "risk_monitor": f"{OUT_BASE}/risk_monitor/risk_report_live.json",
}


def print_header(title):
    print("\n" + "=" * 70)
    print(f"=== {title.upper()} ===")
    print("=" * 70)


def show_file(path):
    if not os.path.exists(path):
        print(f"[!] Arquivo não encontrado: {path}")
        return

    print(f"\nArquivo: {path}")

    try:
        if path.endswith(".json"):
            with open(path, "r", encoding="utf-8") as f:
                data = json.load(f)
                print(json.dumps(data, indent=4))
        else:
            with open(path, "r", encoding="utf-8") as f:
                print(f.read())
    except Exception as e:
        print(f"[ERRO] Não foi possível ler o arquivo: {e}")


def run_viewer():
    print("\n=== MK0 REPORT VIEWER v1 ===")
    print(f"Horário: {datetime.now()}")
    print("\nAbrindo relatórios...\n")

    for key, path in REPORT_LOCATIONS.items():
        print_header(key)
        show_file(path)


if __name__ == "__main__":
    run_viewer()
