# ==========================================================
# MK0 — EVOLUTION CYCLE ENGINE (Versão 1)
# ==========================================================
# Este módulo roda a evolução paralela real:
#
#   • Executa o ciclo completo Mk0Operator (E56–E65)
#   • Executa MiniLabs
#   • Compara baseline vs. best_lab
#   • Registra histórico
#   • Repete automaticamente
#
# Esta é a primeira versão de execução contínua.
# ==========================================================

import time
from datetime import datetime
from .mk0_evolution_engine import Mk0EvolutionEngine


class Mk0EvolutionCycle:
    def __init__(self, num_labs=5, interval_seconds=5):
        self.engine = Mk0EvolutionEngine(num_labs=num_labs)
        self.interval = interval_seconds
        self.history = []
        print(f"[EC] Evolution Cycle inicializado (intervalo = {self.interval}s).")

    # ------------------------------------------------------
    # Executa UM ciclo evolutivo completo
    # ------------------------------------------------------
    def run_one_cycle(self):
        print("\n[EC] ===== Novo ciclo evolutivo =====")

        result = self.engine.run_evolution_cycle()

        cycle_data = {
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "coherence": result["cycle"]["E65"]["coherence_index"],
            "risk": result["cycle"]["E65"]["risk_level"],
            "readiness": result["cycle"]["E65"]["evolution_readiness"],
            "kernel_mode": result["cycle"]["E65"]["kernel_mode"],
            "baseline_score": result["comparison"]["base_score"],
            "best_lab_score": result["comparison"]["best_lab_score"],
            "improvement": result["comparison"]["improvement"],
        }

        self.history.append(cycle_data)

        # imprime resumo
        print("[EC] Resumo do ciclo:")
        print(cycle_data)

        return result

    # ------------------------------------------------------
    # Executa ciclos infinitos
    # ------------------------------------------------------
    def run_forever(self):
        print("\n[EC] ==== Evolução Pararela Real ATIVADA ====\n")

        while True:
            self.run_one_cycle()
            print(f"[EC] Esperando {self.interval}s para o próximo ciclo...\n")
            time.sleep(self.interval)


# Execução manual
if __name__ == "__main__":
    cycle = Mk0EvolutionCycle(num_labs=5, interval_seconds=5)
    cycle.run_forever()
