"""
MK0 Risk Monitor Loop v1 — Correção v3

Compatível com o RiskReport real do mk0_risk_simulator_v1.
"""

import time
import json
import pandas as pd
from datetime import datetime
from pathlib import Path
from mk0_core.mk0_risk_simulator_v1 import RiskSimulator, RiskConfig


TRADES_PATH = "/home/sergio/Projetos/mark1_2/mark1_v2/reports/mk1_trades_export.csv"
OUT_PATH = "/home/sergio/Projetos/mark0_hippo/projects/mk0_core_test/risk_monitor/risk_report_live.json"


def riskreport_to_dict(report):
    """
    Converte RiskReport → dict serializável (somente atributos existentes)
    """

    return {
        "generated_at": datetime.now().isoformat(),
        "total_return_pct": getattr(report, "total_return_pct", None),
        "annualized_return_pct": getattr(report, "annualized_return_pct", None),
        "max_drawdown_pct": getattr(report, "max_drawdown_pct", None),
        "max_drawdown_raw": getattr(report, "max_drawdown_raw", None),
        "volatility_pct": getattr(report, "volatility_pct", None),
        "sharpe_ratio": getattr(report, "sharpe_ratio", None),
        "num_trades": getattr(report, "num_trades", None),
        "win_rate_pct": getattr(report, "win_rate_pct", None),
        "r_multiple_avg": getattr(report, "r_multiple_avg", None),
        "best_r_multiple": getattr(report, "best_r_multiple", None),
        "worst_r_multiple": getattr(report, "worst_r_multiple", None),
        "mean_return_per_trade": getattr(report, "mean_return_per_trade", None),
        "exposure_pct": getattr(report, "exposure_pct", None),
        "dd_limit_breached": getattr(report, "dd_limit_breached", None),
        "other_limits_breached": getattr(report, "other_limits_breached", None),
        "final_equity": getattr(report, "final_equity", None),
        "equity_curve_len": getattr(report, "equity_curve_len", None)
    }


def run_loop():
    print("=== MK0 RISK MONITOR — LOOP ATIVADO ===")
    print(f"Monitorando trades em: {TRADES_PATH}")
    print(f"Relatório sendo salvo em: {OUT_PATH}")
    print("Pressione CTRL + C para parar.\n")

    # Garante a pasta
    Path(OUT_PATH).parent.mkdir(parents=True, exist_ok=True)

    sim = RiskSimulator(RiskConfig())

    while True:
        try:
            df = pd.read_csv(TRADES_PATH)

            # Executa simulação de risco
            report = sim.evaluate_trades(df)

            # Converter para JSON-compatible
            out_dict = riskreport_to_dict(report)

            # Salvar
            with open(OUT_PATH, "w", encoding="utf-8") as f:
                json.dump(out_dict, f, indent=4)

            print(f"[RISK] ✔ Relatório atualizado às {datetime.now().strftime('%H:%M:%S')}")

        except Exception as e:
            print(f"[RISK] ❌ ERRO NO LOOP: {e}")

        time.sleep(5)


if __name__ == "__main__":
    run_loop()
