#!/usr/bin/env python3
import json
import os
import time
from datetime import datetime

from mk0_core.mk0_evolution_engine import Mk0EvolutionEngine


LOG_DIR = "/home/sergio/Projetos/mark0_hippo/projects/mk0_logs"
PACKET_DIR = "/home/sergio/Projetos/mark0_hippo/projects/mk0_logs_packets"

os.makedirs(LOG_DIR, exist_ok=True)
os.makedirs(PACKET_DIR, exist_ok=True)


def save_cycle_log(cycle: int, result: dict) -> None:
    """Salva o log bruto de um único ciclo."""
    path = os.path.join(LOG_DIR, f"cycle_{cycle:05}.json")
    with open(path, "w") as f:
        json.dump(result, f, indent=2)
    print(f"[LOG] ciclo {cycle} salvo → {path}")


def build_packet_stats(packet_cycles: list) -> dict:
    """Compila estatísticas de 100 ciclos."""
    scores = [c["cycle"]["score"] for c in packet_cycles]

    scores_sorted = sorted(scores, reverse=True)
    max_score = max(scores)
    min_score = min(scores)
    avg_score = sum(scores) / len(scores)

    trend = "estável"
    if avg_score > 0.70:
        trend = "subindo"
    elif avg_score < 0.50:
        trend = "caindo"

    top10 = scores_sorted[:10]

    return {
        "packet_size": len(packet_cycles),
        "score_avg": avg_score,
        "score_max": max_score,
        "score_min": min_score,
        "trend": trend,
        "top10_scores": top10,
        "timestamp": datetime.now().isoformat()
    }


def save_packet(packet_id: int, packet_data: list):
    """Salva um pacote de 100 ciclos."""
    stats = build_packet_stats(packet_data)
    packet_path = os.path.join(PACKET_DIR, f"packet_{packet_id:04}.json")

    with open(packet_path, "w") as f:
        json.dump(stats, f, indent=2)

    print(f"[PACOTE] pacote {packet_id} salvo → {packet_path}")
    print(f"[PACOTE] estatísticas: média={stats['score_avg']:.4f} | max={stats['score_max']:.4f} | tendência={stats['trend']}")


def main():
    eng = Mk0EvolutionEngine(num_labs=5)

    packet_cycles = []
    packet_id = 1
    cycle = 1

    while True:
        try:
            result = eng.run_evolution_cycle()
            score = result["cycle"]["score"]

            print(f"[CICLO {cycle}] SCORE={score:.4f}")

            # salva ciclo individual
            save_cycle_log(cycle, result)

            # adiciona ao pacote
            packet_cycles.append(result)

            # pacotes de 100 ciclos
            if len(packet_cycles) >= 100:
                save_packet(packet_id, packet_cycles)
                packet_cycles = []
                packet_id += 1

            cycle += 1

        except Exception as e:
            print(f"[ERRO NO CICLO {cycle}]: {e}")

        time.sleep(0.35)  # performance perfeita sem esmagar CPU


if __name__ == "__main__":
    main()
