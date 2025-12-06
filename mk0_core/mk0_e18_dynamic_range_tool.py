import os
import json
import numpy as np

LOG_DIR = "/home/sergio/Projetos/mark0_hippo/projects/mk0_reports/evolution_log"
OUT_FILE = os.path.join(LOG_DIR, "e18_stats.json")

def load_logs():
    logs = []
    for fname in os.listdir(LOG_DIR):
        if not fname.endswith(".json"):
            continue
        try:
            with open(os.path.join(LOG_DIR, fname), "r") as f:
                data = json.load(f)
            logs.append(data)
        except:
            continue
    return logs

def extract_scores(logs):
    scores = []
    for log in logs:
        if "insight" in log and "predicted_score" in log["insight"]:
            scores.append(log["insight"]["predicted_score"])
    return scores

def extract_param_stats(logs):
    params = {}

    for log in logs:
        if "final" not in log:
            continue

        for k, v in log["final"].items():
            if k not in params:
                params[k] = []
            params[k].append(v)

    stats = {}
    for k, arr in params.items():
        arr = np.array(arr)
        stats[k] = {
            "min": float(np.min(arr)),
            "max": float(np.max(arr)),
            "mean": float(np.mean(arr))
        }

    return stats

def save_stats(scores, param_stats):
    out = {
        "scores": {
            "min": float(np.min(scores)),
            "max": float(np.max(scores)),
            "mean": float(np.mean(scores)),
            "count": len(scores)
        },
        "final": param_stats
    }

    with open(OUT_FILE, "w") as f:
        json.dump(out, f, indent=4)

    print(f"[E18] ✔ Estatísticas salvas em: {OUT_FILE}")

def run_e18():
    print("[E18] Dynamic Range Expansion — Ferramenta iniciada.")
    logs = load_logs()
    print(f"[E18] Logs carregados: {len(logs)}")

    if len(logs) < 20:
        print("[E18] ❌ Poucos logs. Necessário pelo menos 20 ciclos.")
        return

    scores = extract_scores(logs)
    if len(scores) < 20:
        print("[E18] ❌ Poucos scores válidos.")
        return

    param_stats = extract_param_stats(logs)

    print("\n[E18] ==== Estatísticas gerais ====")
    print(f"[E18] Score mínimo: {np.min(scores):.4f}")
    print(f"[E18] Score médio : {np.mean(scores):.4f}")
    print(f"[E18] Score máximo: {np.max(scores):.4f}")

    print("\n[E18] ==== Estatísticas por parâmetro ====")
    for k, st in param_stats.items():
        print(f"[E18] {k}: min={st['min']:.4f} max={st['max']:.4f} mean={st['mean']:.4f}")

    save_stats(scores, param_stats)
    print("[E18] ✔ Análise concluída e salva.")

if __name__ == "__main__":
    run_e18()
