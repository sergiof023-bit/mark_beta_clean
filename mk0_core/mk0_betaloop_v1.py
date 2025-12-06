"""
MK0 BetaLoop v1 — Loop Contínuo Real
Construtor automático do Mark Zero Beta.
Executa ciclos contínuos do Scheduler + Rebuilder + Validator + TestExecutor + AutoBuilder.

Modo de uso:
    python3 -m mk0_core.mk0_betaloop_v1
    python3 -m mk0_core.mk0_betaloop_v1 --loop
"""

import argparse
import time
from datetime import datetime

from mk0_core.mk0_scheduler_v1 import run_scheduler_pipeline
from mk0_core.mk0_rebuilder_v1 import run_rebuilder
from mk0_core.mk0_validator_v1 import run_validator
from mk0_core.mk0_testexecutor_v1 import run_tests
from mk0_core.mk0_autobuilder_v1 import run_autobuilder

PROJECT_ROOT = "mk0_core"


def run_betaloop_cycle():
    """
    Executa UM ciclo completo do BetaLoop.
    """
    print("")
    print("=== [BETALOOP] CICLO INICIADO ===")
    print(f"[BETALOOP] Horário: {datetime.now()}")
    results = {}

    # 1) Scheduler
    print("[BETALOOP] → Scheduler Pipeline...")
    results["scheduler"] = run_scheduler_pipeline()

    # 2) Rebuilder
    print("[BETALOOP] → Rebuilder...")
    results["rebuilder"] = run_rebuilder(PROJECT_ROOT)

    # 3) Validator
    print("[BETALOOP] → Validator...")
    results["validator"] = run_validator(PROJECT_ROOT)

    # 4) TestExecutor
    print("[BETALOOP] → TestExecutor...")
    results["tests"] = run_tests(PROJECT_ROOT)

    # 5) AutoBuilder
    print("[BETALOOP] → AutoBuilder...")
    results["autobuilder"] = run_autobuilder(PROJECT_ROOT)

    print("[BETALOOP] CICLO CONCLUÍDO.")
    return results


def main(loop: bool):
    """
    Controla se roda um ciclo único ou um loop infinito.
    """
    if not loop:
        print("=== MK0 BetaLoop v1 — Modo Ciclo Único ===")
        run_betaloop_cycle()
        return

    # MODO LOOP CONTÍNUO
    print("=== MK0 BetaLoop v1 — LOOP CONTÍNUO ATIVADO ===")
    print("Pressione CTRL + C para parar.")

    while True:
        try:
            run_betaloop_cycle()
            print("[BETALOOP] Aguardando 5 segundos para o próximo ciclo...")
            time.sleep(5)
        except KeyboardInterrupt:
            print("\n[BETALOOP] Loop contínuo interrompido pelo usuário.")
            break
        except Exception as e:
            print(f"[BETALOOP] ERRO NO CICLO: {e}")
            print("[BETALOOP] Aguardando 5 segundos antes de continuar...")
            time.sleep(5)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--loop", action="store_true", help="Ativa loop contínuo")
    args = parser.parse_args()
    main(loop=args.loop)
