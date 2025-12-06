import random
from mk0_core.mk0_operator import Mk0Operator

NUM_RAMOS = 5
TOTAL_CICLOS = 500_000
PRINT_INTERVAL = 1000


def run_branch():
    op = Mk0Operator()
    result = op.run_cycle_once()
    return result.get("score", None)


def run_multibranch():
    print(f"[MINI-LAB MULTI-RAMOS] Rodando {TOTAL_CICLOS:,} ciclos...")

    best_global_score = -1
    best_global_cycle = None
    best_global_branch = None

    sum_scores = 0
    count_scores = 0

    for ciclo in range(1, TOTAL_CICLOS + 1):

        scores = [run_branch() for _ in range(NUM_RAMOS)]
        best_score = max(scores)
        best_index = scores.index(best_score) + 1

        if best_score is not None:
            sum_scores += best_score
            count_scores += 1

        if best_score is not None and best_score > best_global_score:
            best_global_score = best_score
            best_global_cycle = ciclo
            best_global_branch = best_index

        if ciclo % PRINT_INTERVAL == 0:
            media_parcial = sum_scores / count_scores if count_scores > 0 else 0
            print(
                f"[CICLO {ciclo:,}] melhor_score={best_score:.6f} | ramo_vencedor={best_index} | média_parcial={media_parcial:.6f}"
            )

    media_final = sum_scores / count_scores if count_scores > 0 else 0

    print("\n===== RESUMO FINAL — MINI-LAB 500.000 CICLOS =====")
    print(f"Ciclos totais: {TOTAL_CICLOS:,}")
    print(f"Média geral vencedores: {media_final:.6f}")
    print(f"Melhor score global: {best_global_score:.6f}")
    print(f"Ciclo do melhor score: {best_global_cycle}")
    print(f"Ramo responsável: {best_global_branch}")
    print("====================================================")
    print("[MINI-LAB MULTI-RAMOS] Execução concluída.")


if __name__ == "__main__":
    run_multibranch()
