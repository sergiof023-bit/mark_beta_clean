import numpy as np
import pandas as pd
import time


def to_native(value):
    """
    Converte numpy.int64, numpy.float64 e outros tipos do numpy
    para tipos nativos do Python (int, float, list).
    """
    if isinstance(value, (np.int64, np.int32, np.int16)):
        return int(value)
    if isinstance(value, (np.float64, np.float32)):
        return float(value)
    if isinstance(value, list):
        return [to_native(v) for v in value]
    return value


class RiskEngineV2:
    """
    Motor de risco atualizado, 100% compatível com JSON.
    """

    def __init__(self, starting_capital: float = 1000):
        self.starting_capital = float(starting_capital)

    def process_trades(self, trades_df: pd.DataFrame) -> dict:
        try:
            if trades_df is None or trades_df.empty:
                return self._empty_report()

            required_cols = ["price", "side", "qty", "timestamp"]
            for col in required_cols:
                if col not in trades_df.columns:
                    trades_df[col] = np.nan

            trades_df = trades_df.dropna(subset=["price", "side", "qty"])
            trades_df = trades_df.sort_values(by="timestamp")

            trades_df["price"] = pd.to_numeric(trades_df["price"], errors="coerce")
            trades_df["qty"] = pd.to_numeric(trades_df["qty"], errors="coerce")

            pnl_list = []
            balance = float(self.starting_capital)

            for i in range(1, len(trades_df)):
                prev = trades_df.iloc[i - 1]
                curr = trades_df.iloc[i]

                if prev["side"] == "BUY" and curr["side"] == "SELL":
                    pnl = float((curr["price"] - prev["price"]) * prev["qty"])
                    balance += pnl
                    pnl_list.append(pnl)

                elif prev["side"] == "SELL" and curr["side"] == "BUY":
                    pnl = float((prev["price"] - curr["price"]) * prev["qty"])
                    balance += pnl
                    pnl_list.append(pnl)

            total_pnl = float(round(balance - self.starting_capital, 2))

            wins = sum(p > 0 for p in pnl_list)
            losses = sum(p < 0 for p in pnl_list)
            total_trades = wins + losses
            winrate = float(round((wins / total_trades) * 100, 2)) if total_trades > 0 else 0.0

            peak = float(self.starting_capital)
            max_drawdown = 0.0
            temp_balance = float(self.starting_capital)

            for p in pnl_list:
                temp_balance += p
                if temp_balance > peak:
                    peak = temp_balance
                dd = peak - temp_balance
                if dd > max_drawdown:
                    max_drawdown = float(dd)

            report = {
                "timestamp": float(time.time()),
                "starting_capital": float(self.starting_capital),
                "final_balance": float(round(balance, 2)),
                "pnl": float(total_pnl),
                "winrate": float(winrate),
                "total_trades": int(total_trades),
                "max_drawdown": float(round(max_drawdown, 2)),
                "trade_history": [float(x) for x in pnl_list[-20:]],
                "status": "ok"
            }

            return report

        except Exception as e:
            print(f"[RiskEngineV2] Erro ao processar trades: {e}")
            return self._empty_report()

    def _empty_report(self) -> dict:
        return {
            "timestamp": float(time.time()),
            "starting_capital": float(self.starting_capital),
            "final_balance": float(self.starting_capital),
            "pnl": 0.0,
            "winrate": 0.0,
            "total_trades": 0,
            "max_drawdown": 0.0,
            "trade_history": [],
            "status": "no_trades"
        }
