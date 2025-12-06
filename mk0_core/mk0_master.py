import json
import os
from mk0_core.integration.mk1_pipeline import Mk1Pipeline


class Mk0Master:
    """
    Controlador de alto nível do MK0.
    Ele gerencia:
    - ciclos completos
    - execução de pipelines
    - relatórios
    - comunicação com MK1 via pipeline
    """

    def __init__(self):
        self.pipeline = Mk1Pipeline()

    def run_full_cycle(self):
        print("\n=== MK0 MASTER → CICLO COMPLETO ===")

        result = self.pipeline.full_pipeline()

        cycle_report = {
            "status": "cycle_completed",
            "pipeline_result": result
        }

        output_path = "/home/sergio/Projetos/mark0_hippo/mk0_core/docs/last_cycle_report.json"

        with open(output_path, "w") as f:
            json.dump(cycle_report, f, indent=4)

        print(f"\n→ Relatório do ciclo salvo em:\n{output_path}\n")

        return cycle_report

    def quick_status(self):
        print("\n=== MK0 MASTER → STATUS RÁPIDO ===")

        status = {
            "master": "online",
            "pipeline_ready": True,
            "mk1_root": self.pipeline.mk1_root
        }

        return status
