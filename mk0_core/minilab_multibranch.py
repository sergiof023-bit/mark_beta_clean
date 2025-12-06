import sys
import statistics

ROOT_DIR = "/home/sergio/Projetos/mark0_hippo"
if ROOT_DIR not in sys.path:
    sys.path.append(ROOT_DIR)

from mk0_core.mk0_evolution_engine import Mk0EvolutionEngine


def run_multibranch_simulation(num_branches=5, cycles=100000):
    print(f"\n[MINI-LAB MULTI-RAMOS] Rodando {num_branches} ramos por ciclo, por {cycles} ciclos...\n")

    branches = [Mk0EvolutionEngine(num_labs=5) for _ in range(num_branches)]

    winner_scores = []
    global_best = None
    global_best_cycle = None
    global_best_branch = None

    for cycle in range(cycles):
        scores = []

        for b in range(num_branches):
            result = branches[b].run_evolution_cycle()
            score = result.get("score", None)
            scores.append(score)

        best_idx = max(range(num_branches), key=lambda i: scores[i])
        best_score = scores[best_idx]
        winner_scores.append(best_score)

        # Atualizar melhor score global
        if global_best is None or best_score > global_best:
            global_best = best_score
            global_best_cycle = cycle + 1
            global_best_branch = best_idx + 1

        # Impressões controladas
        if cycle < 20 or (cycle + 1) % 500 == 0 or (cycle + 1) == cycles:
            print(f"\n=== CICLO {cycle + 1} ===")
            for b_idx, s in enumerate(scores, start=1):
                print(f"  Ramo {b_idx}: score={s}")
            print(f"\n  → Ramo vencedor: {best_idx + 1} com score={best_score}")
            print(f"  → Scores do ciclo: {scores}")

    # RELATÓRIO FINAL
    print("\n[RESUMO — MINI-LAB MULTI-RAMOS / PERFORMANCE 10.000 CICLOS]\n")

    avg = statistics.mean(winner_scores)
    stdev = statistics.stdev(winner_scores) if len(winner_scores) > 1 else 0
    peaks = [s for s in winner_scores if s >= 0.80]

    print(f"Ciclos totais: {cycles}")
    print(f"Média geral dos vencedores: {avg:.6f}")
    print(f"Desvio padrão dos vencedores: {stdev:.6f}")
    print(f"\nMelhor score global: {global_best:.6f}")
    print(f"Aconteceu no ciclo: {global_best_cycle}")
    print(f"Ramo responsável: {global_best_branch}")

    print(f"\nPicos >= 0.80: {len(peaks)}")
    print(f"Proporção de picos: {len(peaks) / cycles:.2%}")

    print("\n[MINI-LAB MULTI-RAMOS] Simulação concluída.\n")


if __name__ == "__main__":
    run_multibranch_simulation(num_branches=5, cycles=10000)
