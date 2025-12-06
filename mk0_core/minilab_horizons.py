# ===== MINI-LAB: HORIZONTES EVOLUTIVOS PROFUNDOS =====
# Teste com memória longa — cada ramo evolui com histórico próprio

import math
import random
from mk0_core.mk0_operator import Mk0Operator

# --------------------------------------------------------
# CONFIGURAÇÃO DO EXPERIMENTO
# --------------------------------------------------------
NUM_RAMOS = 5
TOTAL_CICLOS = 100_000
PRINT_INTERVAL = 1000  # imprime a cada 1000 ciclos


class BranchStats:
    def __init__(self, idx: int):
        self.idx = idx
        self.operator = Mk0Operator()
        self.best_score = -1.0
        self.sum_scores = 0.0
        self.count_scores = 0
        self.wins = 0

    def run_cycle(self):
        result = self.operator.run_cycle_once()
        score = result.get("score", None)
        if score is None:
            return None

        # Atualiza memória do ramo
        self.sum_scores += score
        self.count_scores += 1
        if score > self.best_score:
            self.best_score = score

        return score


def run_horizon_lab():
    print("\n=== MINI-LAB — HORIZONTES EVOLUTIVOS (100k ciclos) ===\n")

    branches = [BranchStats(i + 1) for i in range(NUM_RAMOS)]
    global_best_score = -1
    global_best_cycle = None
    global_best_branch = None

    for ciclo in range(1, TOTAL_CICLOS + 1):
        cycle_scores = []

        # Rodar todos os ramos
        for branch in branches:
            score = branch.run_cycle()
            cycle_scores.append(score)

        # Determinar vencedor do ciclo
        best_score = max(cycle_scores)
        winner_index = cycle_scores.index(best_score)
        branches[winner_index].wins += 1

        # Atualizar melhor global
        if best_score > global_best_score:
            global_best_score = best_score
            global_best_cycle = ciclo
            global_best_branch = winner_index + 1

        # Log parcial
        if ciclo % PRINT_INTERVAL == 0:
            print(
                f"[CICLO {ciclo}] melhor_score={global_best_score:.6f} "
                f"| ramo_vencedor={global_best_branch} "
                f"| média_global={global_best_score:.6f}"
            )

    # ------------------------------
    # RESUMO FINAL
    # ------------------------------
    print("\n===== RESUMO FINAL — MINI-LAB HORIZONTES =====")
    print(f"Ciclos totais: {TOTAL_CICLOS}")
    print(f"Melhor score global: {global_best_score:.6f}")
    print(f"Ocorreu no ciclo: {global_best_cycle}")
    print(f"Ramo responsável: {global_best_branch}")

    print("\n--- Estatísticas por ramo ---")
    for b in branches:
        media = b.sum_scores / b.count_scores if b.count_scores > 0 else 0
        print(
            f"Ramo {b.idx}: vitórias={b.wins} | melhor={b.best_score:.6f} | média={media:.6f}"
        )

    print("===============================================")


if __name__ == "__main__":
    run_horizon_lab()
