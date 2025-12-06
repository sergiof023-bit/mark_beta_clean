import json
import os

class Mk0AutoRange:
    """
    E19 — Dynamic Auto-Range Update
    Lê os logs da E18 e ajusta automaticamente os ranges do Mk0Brain.
    """

    def __init__(self, log_dir):
        self.log_dir = log_dir
        self.stats_file = os.path.join(log_dir, "e18_stats.json")

    def load_stats(self):
        if not os.path.exists(self.stats_file):
            print("[E19] ❌ Nenhum arquivo e18_stats.json encontrado.")
            return None

        try:
            with open(self.stats_file, "r") as f:
                data = json.load(f)
            print("[E19] Estatísticas carregadas.")
            return data
        except Exception as e:
            print(f"[E19] ❌ Erro ao ler estatísticas: {e}")
            return None

    def compute_new_ranges(self, stats):
        print("[E19] Gerando novos ranges…")
        new_ranges = {}

        for param, block in stats["final"].items():
            p_min = block["min"]
            p_max = block["max"]

            span = p_max - p_min
            expand_low = p_min - (0.2 * span)
            expand_high = p_max + (0.2 * span)

            if expand_low < 0:
                expand_low = 0.0

            new_ranges[param] = (round(expand_low, 6), round(expand_high, 6))

            print(f"[E19] {param}: {expand_low:.4f} → {expand_high:.4f}")

        return new_ranges

    def save_new_ranges(self, ranges):
        out = os.path.join(self.log_dir, "e19_ranges.json")
        try:
            with open(out, "w") as f:
                json.dump(ranges, f, indent=4)
            print(f"[E19] ✔ Novos ranges salvos em: {out}")
        except Exception as e:
            print(f"[E19] ❌ Erro ao salvar ranges: {e}")

    def run(self):
        stats = self.load_stats()
        if stats is None:
            print("[E19] Encerrado — nenhum dado carregado.")
            return

        ranges = self.compute_new_ranges(stats)
        self.save_new_ranges(ranges)


if __name__ == "__main__":
    tool = Mk0AutoRange(
        "/home/sergio/Projetos/mark0_hippo/projects/mk0_reports/evolution_log"
    )
    tool.run()
