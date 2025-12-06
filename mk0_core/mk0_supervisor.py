import os
import json
from datetime import datetime
from mk0_core.mk0_observer import Mk0Observer


class Mk0Supervisor:
    """
    Mk0Supervisor — Evolver Insight Engine (E45)
    -------------------------------------------
    Mini-VIL Supervisor v2 (modo leitura/insights).

    Funções principais:
    • Ler mapas evolutivos (v1 e v2) via Mk0Observer
    • Ler últimos ciclos de log
    • Destacar:
        - parâmetro mais ajustado
        - parâmetro com tendência mais forte (up/down)
        - melhor ciclo (maior score)
        - pior ciclo (menor score)
        - fase atual: mais agressiva, moderada ou suave
    • Produzir um relatório de insights evolutivos do Mk0
    """

    def __init__(self):
        self.observer = Mk0Observer()
        self.log_dir = self.observer.log_dir
        self.map_v1_path = self.observer.map_v1_path
        self.map_v2_path = self.observer.map_v2_path

    # ======================================================
    # Utilitários internos
    # ======================================================
    def _load_json(self, path):
        if not os.path.exists(path):
            return None
        try:
            with open(path, "r") as f:
                return json.load(f)
        except Exception as e:
            print(f"[SUPERVISOR] ⚠ Erro ao ler {path}: {e}")
            return None

    def _list_log_files(self, limit=50):
        if not os.path.isdir(self.log_dir):
            return []

        files = [
            f for f in os.listdir(self.log_dir)
            if f.startswith("log_") and f.endswith(".json")
        ]
        files.sort(reverse=True)
        return [os.path.join(self.log_dir, f) for f in files[:limit]]

    # ======================================================
    # Coleta de dados base
    # ======================================================
    def load_data(self):
        map_v1 = self._load_json(self.map_v1_path) or []
        map_v2 = self._load_json(self.map_v2_path) or {}
        logs = []

        for path in self._list_log_files(limit=50):
            data = self._load_json(path)
            if data:
                logs.append(data)

        return map_v1, map_v2, logs

    # ======================================================
    # Insight 1: Parâmetro mais ajustado
    # ======================================================
    def _most_targeted_param(self, map_v1):
        if not map_v1:
            return None, 0

        counter = {}
        for entry in map_v1:
            param = entry.get("target_param")
            if not param:
                continue
            counter[param] = counter.get(param, 0) + 1

        best_param = max(counter, key=counter.get)
        return best_param, counter[best_param]

    # ======================================================
    # Insight 2: Parâmetro com tendência mais forte
    # ======================================================
    def _strongest_trend(self, map_v2):
        """
        Escolhe o parâmetro com maior |avg_delta|,
        indicando tendência mais forte (pra cima ou pra baixo).
        """
        if not map_v2:
            return None, None

        best_param = None
        best_intensity = 0.0
        best_info = None

        for param, info in map_v2.items():
            avg_delta = info.get("avg_delta", 0.0)
            intensity = abs(avg_delta)

            if intensity > best_intensity:
                best_intensity = intensity
                best_param = param
                best_info = info

        return best_param, best_info

    # ======================================================
    # Insight 3: Melhor e pior ciclo
    # ======================================================
    def _best_and_worst_cycles(self, logs):
        if not logs:
            return None, None

        best = None
        worst = None

        for data in logs:
            score = data.get("score")
            if score is None:
                continue

            if best is None or score > best.get("score", -1):
                best = data

            if worst is None or score < worst.get("score", 2):
                worst = data

        return best, worst

    # ======================================================
    # Insight 4: Intensidade média da fase atual
    # ======================================================
    def _phase_intensity(self, logs, window=10):
        """
        Usa os últimos N ciclos para determinar se a fase atual
        é mais agressiva, moderada ou suave.
        Neste seed, usamos só a média de |delta| dos parametros_target.
        """
        if not logs:
            return "desconhecida", 0.0

        # Carregar evolution_map_v1 para correlacionar
        map_v1 = self._load_json(self.map_v1_path) or []
        if not map_v1:
            return "desconhecida", 0.0

        recent_entries = map_v1[-window:]
        if not recent_entries:
            recent_entries = map_v1

        deltas = [abs(e.get("delta", 0.0)) for e in recent_entries]
        if not deltas:
            return "desconhecida", 0.0

        avg_intensity = sum(deltas) / len(deltas)

        # Heurística simples para classificação de fase
        if avg_intensity > 15:
            phase = "agressiva"
        elif avg_intensity > 5:
            phase = "moderada"
        else:
            phase = "suave"

        return phase, avg_intensity

    # ======================================================
    # Impressão formatada de ciclo
    # ======================================================
    def _format_cycle(self, data):
        ts = data.get("timestamp")
        score = data.get("score")
        proposal = data.get("proposal", {})
        target = proposal.get("adjust")
        direction = proposal.get("direction")

        try:
            ts_short = datetime.fromisoformat(ts).strftime("%Y-%m-%d %H:%M:%S")
        except Exception:
            ts_short = ts

        return ts_short, score, target, direction

    # ======================================================
    # Relatório consolidado de insights
    # ======================================================
    def insight_report(self):
        print("[SUPERVISOR] === EVOLVER INSIGHT ENGINE (E45) ATIVO ===")

        map_v1, map_v2, logs = self.load_data()

        if not logs:
            print("[SUPERVISOR] ⚠ Nenhum log encontrado. Nada para analisar.")
            return

        # 1 — parâmetro mais visado
        most_param, most_count = self._most_targeted_param(map_v1)

        # 2 — tendência mais forte
        trend_param, trend_info = self._strongest_trend(map_v2)

        # 3 — melhor e pior ciclo
        best, worst = self._best_and_worst_cycles(logs)

        # 4 — intensidade da fase atual
        phase, avg_intensity = self._phase_intensity(logs)

        print("\n[INSIGHT] === RESUMO GERAL ===")
        print(f"  • Fase atual de evolução: {phase} (intensidade média ~ {avg_intensity:.2f})")

        if most_param:
            print(f"  • Parâmetro mais ajustado: {most_param} (alvo em {most_count} ciclos)")
        else:
            print("  • Parâmetro mais ajustado: indefinido (dados insuficientes)")

        if trend_param and trend_info:
            print(f"  • Parâmetro com tendência mais forte: {trend_param}")
            print(f"      - avg_delta: {trend_info.get('avg_delta'):.4f}")
            print(f"      - tendência geral: {trend_info.get('overall_trend')}")
            print(f"      - tendência recente: {trend_info.get('recent_trend')}")
        else:
            print("  • Nenhuma tendência forte detectada ainda.")

        if best:
            ts_b, score_b, target_b, dir_b = self._format_cycle(best)
            print("\n  • Melhor ciclo recente:")
            print(f"      - timestamp: {ts_b}")
            print(f"      - score: {score_b}")
            print(f"      - parâmetro alvo: {target_b}")
            print(f"      - direção proposta: {dir_b}")

        if worst:
            ts_w, score_w, target_w, dir_w = self._format_cycle(worst)
            print("\n  • Pior ciclo recente:")
            print(f"      - timestamp: {ts_w}")
            print(f"      - score: {score_w}")
            print(f"      - parâmetro alvo: {target_w}")
            print(f"      - direção proposta: {dir_w}")

        print("\n[INSIGHT] === VISÃO DE CICLOS RECENTES ===")
        for data in logs[:5]:
            ts, score, target, direction = self._format_cycle(data)
            print(f"  • {ts} | score={score} | alvo={target} | direção={direction}")


# ==========================================================
# Execução direta (python -m mk0_core.mk0_supervisor)
# ==========================================================
if __name__ == "__main__":
    sup = Mk0Supervisor()
    sup.insight_report()
