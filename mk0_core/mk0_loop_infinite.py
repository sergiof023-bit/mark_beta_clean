# ============================================
# Mk0 Loop Infinite — HARDCORE MODE (48 LABS)
# ============================================

import time
import json
from datetime import datetime

from .mk0_evolution_engine import Mk0EvolutionEngine

CONFIG_PATH = "/root/mark0/mark0_beta_clean/mk0_config.json"


class Mk0LoopInfinite:
    """
    Loop evolutivo principal do Mk0 Beta Clean.
    Agora configurado para 48 MiniLabs (modo Hardcore).
    """

    def __init__(self):
        self.config = self._load_config()

        # MODO HARDCORE: 48 MiniLabs simultâneos
        self.engine = Mk0EvolutionEngine(num_labs=48)

        print("✔ Hub desativado — pulando registro no MarkHub.")
        print("✔ MODO HARDCORE ATIVADO — 48 MiniLabs operando.")

    # --------------------------------------------------------
    # CONFIG
    # --------------------------------------------------------
    def _load_config(self):
        try:
            with open(CONFIG_PATH, "r") as f:
                return json.load(f)
        except FileNotFoundError:
            return {"version": 1}

    def _save_config(self):
        with open(CONFIG_PATH, "w") as f:
            json.dump(self.config, f, indent=2)

    # --------------------------------------------------------
    # LOOP PRINCIPAL
    # --------------------------------------------------------
    def run(self):
        print("=== Mk0 Beta — Loop Evolutivo Infinito (Hardcore 48 Labs) ===")

        while True:
            try:
                cycle_result = self.engine.run_evolution_cycle()

                cycle_id = cycle_result.get("cycle_id")
                score = cycle_result.get("score")
                best = cycle_result.get("best_score")

                print(f"[{datetime.now()}] [CICLO {cycle_id}] SCORE={score} | BEST={best}")

            except Exception as e:
                print(f"[ERRO] Falha no ciclo: {e}")

            time.sleep(0.01)


# --------------------------------------------------------
# ENTRYPOINT
# --------------------------------------------------------
if __name__ == "__main__":
    loop = Mk0LoopInfinite()
    loop.run()
