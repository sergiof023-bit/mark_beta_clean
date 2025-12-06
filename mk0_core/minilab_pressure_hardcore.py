import statistics
from mk0_core.mk0_operator import Mk0Operator


# ================================
#  MINI-LAB HARDCORE PRESSURE MODE
# ================================
#
# Ideia:
# - Usar o Mk0Operator já integrado ao MetaHulus Hardcore.
# - Rodar muitos ciclos (pressão bruta) e medir:
#     • média dos scores
#     • melhor score
#     • quantidade de "falhas duras" (score < 0.50)
#     • streaks de alta performance (score >= 0.80)
# - Isso NÃO mexe no DNA nem nas regras internas.
#   Só coloca o sistema sob exposição prolongada e
#   mostra como ele se comporta sob carga.

TOTAL_CICLOS = 100_000
PRINT_INTERVAL = 1_000  # imprime a cada 1000 ciclos


def run_hardcore_pressure(total_ciclos: int = TOTAL_CICLOS) -> None:
    operator = Mk0Operator()

    scores = []
    best_score = 0.0

    hard_failures = 0           # contagem de scores < 0.50
    high_streak = 0             # streak atual de scores >= 0.80
    max_high_streak = 0         # maior streak de alta
    high_hits = 0               # quantos ciclos tiveram score >= 0.80

    for ciclo in range(1, total_ciclos + 1):
        result = operator.run_cycle_once()
        score = float(result.get("score", 0.0))

        scores.append(score)
        if score > best_score:
            best_score = score

        # Falhas duras (abaixo de 0.50)
        if score < 0.50:
            hard_failures += 1

        # Alta performance (>= 0.80)
        if score >= 0.80:
            high_hits += 1
            high_streak += 1
        else:
            if high_streak > max_high_streak:
                max_high_streak = high_streak
            high_streak = 0

        # Log periódico
        if ciclo % PRINT_INTERVAL == 0:
            media_parcial = sum(scores) / len(scores)
            print(
                f"[CICLO {ciclo}] "
                f"score={score:.6f} | "
                f"média_parcial={media_parcial:.6f} | "
                f"melhor={best_score:.6f} | "
                f"falhas_hard={hard_failures} | "
                f"high_hits={high_hits}"
            )

    # Ajuste final de streak máximo
    if high_streak > max_high_streak:
        max_high_streak = high_streak

    media_geral = sum(scores) / len(scores) if scores else 0.0
    desvio = statistics.pstdev(scores) if len(scores) > 1 else 0.0
    proporcao_high = high_hits / len(scores) if scores else 0.0

    print("\n===== HARDCORE PRESSURE MODE — RESUMO FINAL =====")
    print(f"Ciclos totais: {len(scores)}")
    print(f"Média geral dos scores: {media_geral:.6f}")
    print(f"Desvio padrão: {desvio:.6f}")
    print(f"Melhor score observado: {best_score:.6f}")
    print(f"Falhas duras (score < 0.50): {hard_failures}")
    print(f"High-hits (score >= 0.80): {high_hits} "
          f"({proporcao_high * 100:.2f}% dos ciclos)")
    print(f"Maior sequência contínua de high-hits: {max_high_streak}")
    print("===== HARDCORE PRESSURE MODE FINALIZADO =====")


if __name__ == "__main__":
    print("[HARDCORE] Iniciando Mini-Lab Pressure Mode com exposição prolongada...")
    run_hardcore_pressure()
