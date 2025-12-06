import os
import json
from datetime import datetime


class Mk0Observer:
    """
    Mk0Observer — Mini-VIL Observer v1
    ----------------------------------
    Primeira célula cognitiva de observação do Mk0.

    Funções principais:
    • Ler evolution_map_v2.json (tendências evolutivas)
    • Ler últimos logs de ciclo (log_*.json)
    • Resumir o estado evolutivo atual
    • Preparar terreno para análises mais profundas (Mini-VIL futuro)
    """

    def __init__(self):
        self.log_dir = (
            "/home/sergio/Projetos/mark0_hippo/projects/"
            "mk0_reports/evolution_log/"
        )
        self.map_v1_path = os.path.join(self.log_dir, "evolution_map_v1.json")
        self.map_v2_path = os.path.join(self.log_dir, "evolution_map_v2.json")

    # ======================================================
    # Utilitários de leitura segura
    # ======================================================
    def _load_json(self, path):
        if not os.path.exists(path):
            return None
        try:
            with open(path, "r") as f:
                return json.load(f)
        except Exception as e:
            print(f"[OBSERVER] ⚠ Erro ao ler {path}: {e}")
            return None

    def _list_log_files(self, limit=5):
        if not os.path.isdir(self.log_dir):
            return []

        files = [
            f for f in os.listdir(self.log_dir)
            if f.startswith("log_") and f.endswith(".json")
        ]
        files.sort(reverse=True)
        return [os.path.join(self.log_dir, f) for f in files[:limit]]

    # ======================================================
    # Leitura de mapas
    # ======================================================
    def load_maps(self):
        map_v1 = self._load_json(self.map_v1_path)
        map_v2 = self._load_json(self.map_v2_path)

        if map_v1 is None:
            print("[OBSERVER] ⚠ evolution_map_v1.json não encontrado.")
        else:
            print("[OBSERVER] ✔ evolution_map_v1.json carregado.")

        if map_v2 is None:
            print("[OBSERVER] ⚠ evolution_map_v2.json não encontrado.")
        else:
            print("[OBSERVER] ✔ evolution_map_v2.json carregado.")

        return map_v1, map_v2

    # ======================================================
    # Analisar tendências do EvolutionMap v2
    # ======================================================
    def summarize_trends(self, map_v2):
        if not map_v2:
            print("[OBSERVER] ⚠ Nenhuma tendência disponível no EvolutionMap v2.")
            return

        print("\n[OBSERVER] === TENDÊNCIAS EVOLUTIVAS (EvolutionMap v2) ===")
        for param, info in map_v2.items():
            cycles = info.get("cycles")
            avg_delta = info.get("avg_delta")
            overall_trend = info.get("overall_trend")
            recent_trend = info.get("recent_trend")

            print(f"\n[PARAM] {param}")
            print(f"  • ciclos observados: {cycles}")
            print(f"  • delta médio: {avg_delta:.4f}")
            print(f"  • tendência geral: {overall_trend}")
            print(f"  • tendência recente (últimos ciclos): {recent_trend}")

    # ======================================================
    # Ler últimos logs e extrair visão rápida
    # ======================================================
    def summarize_recent_cycles(self, limit=5):
        log_files = self._list_log_files(limit=limit)
        if not log_files:
            print("[OBSERVER] ⚠ Nenhum log de ciclo encontrado.")
            return

        print("\n[OBSERVER] === ÚLTIMOS CICLOS EVOLUTIVOS ===")
        for path in log_files:
            data = self._load_json(path)
            if not data:
                continue

            ts = data.get("timestamp")
            score = data.get("score")
            proposal = data.get("proposal", {})
            target = proposal.get("adjust")
            direction = proposal.get("direction")

            try:
                ts_short = datetime.fromisoformat(ts).strftime("%Y-%m-%d %H:%M:%S")
            except Exception:
                ts_short = ts

            print(f"\n[CICLO] {ts_short}")
            print(f"  • score: {score}")
            print(f"  • parâmetro alvo: {target}")
            print(f"  • direção proposta: {direction}")

    # ======================================================
    # Visão consolidada
    # ======================================================
    def full_report(self):
        print("[OBSERVER] === MINI-VIL OBSERVER v1 ATIVO ===")

        map_v1, map_v2 = self.load_maps()
        self.summarize_trends(map_v2)
        self.summarize_recent_cycles(limit=5)


# ==========================================================
# Execução direta (python -m mk0_core.mk0_observer)
# ==========================================================
if __name__ == "__main__":
    observer = Mk0Observer()
    observer.full_report()
