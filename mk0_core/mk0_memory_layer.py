import json
from pathlib import Path

class MemoryLayer:
    """
    E14 — Camada de Memória Evolutiva
    Coleta os últimos ciclos, filtra os bons e ajusta ranges internos.
    """

    def __init__(self, max_history=50):
        self.max_history = max_history
        self.history = []
        self.memory_path = Path("/home/sergio/Projetos/mark0_hippo/projects/mk0_reports/memory/memory_log.json")
        self.memory_path.parent.mkdir(parents=True, exist_ok=True)
        self.load_memory()

    def load_memory(self):
        if self.memory_path.exists():
            try:
                self.history = json.loads(self.memory_path.read_text())
            except:
                self.history = []

    def save_memory(self):
        data = json.dumps(self.history, indent=2)
        self.memory_path.write_text(data)

    def add_cycle(self, record):
        """
        Armazena ciclos e remove excedentes.
        """
        self.history.append(record)

        if len(self.history) > self.max_history:
            self.history = self.history[-self.max_history:]

        self.save_memory()

    def get_best_cycles(self, top_k=10):
        """
        Retorna os melhores ciclos (por predicted_score).
        """
        valid = [r for r in self.history if r["insight"]["predicted_score"] is not None]
        ordered = sorted(valid, key=lambda x: x["insight"]["predicted_score"], reverse=True)
        return ordered[:top_k]

    def compute_calibration(self):
        """
        Identifica ranges de estabilidade com base na memória.
        """
        best = self.get_best_cycles(top_k=10)
        if not best:
            return None

        merged = {}
        keys = best[0]["params_blend"].keys()

        for k in keys:
            values = [b["params_blend"][k] for b in best]
            merged[k] = {
                "min": min(values),
                "max": max(values),
                "avg": sum(values) / len(values)
            }

        return merged
