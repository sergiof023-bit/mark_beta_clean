# ============================================================
# Mk0 Operator — Integrado com AutoDiscovery de MiniLabs
# ============================================================

import time
from mk0_core.mk0_discovery import autodiscover_minilabs
from mk0_core.mk0_evolution_engine import Mk0EvolutionEngine


class Mk0Operator:

    def __init__(self):
        print("[OPERATOR] Inicializando Mk0 Operator...")

        # AutoDiscovery dos MiniLabs
        self.minilabs = autodiscover_minilabs()

        if len(self.minilabs) == 0:
            print("[OPERATOR] Nenhum MiniLab detectado! Rodando em modo local.")
            num_labs = 1
        else:
            print(f"[OPERATOR] MiniLabs detectados: {len(self.minilabs)}")
            num_labs = len(self.minilabs)

        # Inicializa o Evolution Engine com o número correto de MiniLabs
        self.engine = Mk0EvolutionEngine(num_labs=num_labs)
        print(f"[OPERATOR] Evolution Engine pronto com {num_labs} MiniLabs.")

    def run_cycle_once(self):
        print("[OPERATOR] Rodando ciclo único do Mk0...")

        # Aqui está a correção: sua engine usa run_cycle()
        result = self.engine.run_cycle()

        print("[OPERATOR] Ciclo finalizado.")
        return result

    def run_forever(self):
        print("[OPERATOR] Iniciando ciclo contínuo Mk0...")
        while True:
            self.run_cycle_once()
            time.sleep(1)


if __name__ == "__main__":
    op = Mk0Operator()
    op.run_forever()
