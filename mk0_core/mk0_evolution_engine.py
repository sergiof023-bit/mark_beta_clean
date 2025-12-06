# ============================================
# Mk0 Evolution Engine – Núcleo Evolutivo
# ============================================

import time
import random
from datetime import datetime


class Mk0EvolutionEngine:
    def __init__(self, num_labs=16):
        self.num_labs = num_labs

    # --------------------------------------------------------
    # EXECUTA UM CICLO COMPLETO DE EVOLUÇÃO
    # --------------------------------------------------------
    def run_evolution_cycle(self):
        """
        Executa um ciclo de evolução:
        - roda N MiniLabs
        - coleta scores
        - calcula média e best
        - devolve resumo estruturado
        """

        labs = []
        scores = []

        # Simulação de Labs (placeholder)
        for lab_id in range(self.num_labs):
            score = random.uniform(0.55, 0.90)
            scores.append(score)

            labs.append({
                "lab_id": lab_id,
                "score": score,
                "timestamp": time.time()
            })

        avg_score = sum(scores) / len(scores)
        best_score = max(scores)
        cycle_id = int(time.time())

        # 🔥 AQUI ESTÁ A CORREÇÃO: incluir "score": avg_score
        return {
            "cycle_id": cycle_id,
            "timestamp": str(datetime.now()),
            "num_labs": self.num_labs,
            "score": avg_score,          # <<< ESSENCIAL para o LOOP
            "avg_score": avg_score,
            "best_score": best_score,
            "labs": labs
        }
