# =============================================================
# MK0 META-HULUS LOOP — HARDCORE v1.0
# Loop evolutivo principal: executa o EvolutionEngine,
# aplica ajustes contínuos e imprime métricas.
# =============================================================

import time
from mk0_core.mk0_evolution_engine import Mk0EvolutionEngine

class Mk0MetaHulusLoop:
    def __init__(self, num_labs=5, delay=0.0):
        self.engine = Mk0EvolutionEngine(num_labs=num_labs)
        self.delay = delay
        print("[META-HULUS LOOP] Núcleo MetaHulus ativado.")

    # =========================================================
    # EXECUTA CICLOS EVOLUTIVOS
    # =========================================================
    def start(self, ciclos=1000):
        print(f"[META-HULUS LOOP] Iniciando {ciclos} ciclos Hardcore...")

        for i in range(1, ciclos + 1):

            result = self.engine.run_evolution_cycle()
            score = result["melhor_score"]

            # Impressão cada 100 ciclos
            if i % 100 == 0:
                print(f"[CICLO {i}] score={score:.6f}")

            # Delay opcional (pode ser 0.0)
            if self.delay > 0:
                time.sleep(self.delay)

        print("===== META-HULUS LOOP FINALIZADO =====")



# =============================================================
# EXECUÇÃO DIRETA VIA TERMINAL
# =============================================================
if __name__ == "__main__":
    loop = Mk0MetaHulusLoop(num_labs=5, delay=0.0)
    loop.start(ciclos=50000)
