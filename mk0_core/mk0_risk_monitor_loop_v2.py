import argparse
import json
import os
import time
import pandas as pd

from mk0_core.mk0_risk_engine_v2 import RiskEngineV2


def load_trades_csv(path: str):
    """
    Lê o arquivo CSV de trades do Mark I.
    Retorna um DataFrame ou None se o arquivo não existir.
    """
    if not os.path.exists(path):
        print(f"[RISK v2] ⚠ Arquivo de trades não encontrado: {path}")
        return None

    try:
        df = pd.read_csv(path)
        return df
    except Exception as e:
        print(f"[RISK v2] ⚠ Erro ao ler CSV {path}: {e}")
        return None


def run_risk_loop(trades_path, output_path, starting_capital, interval):
    print("=== MK0 RISK MONITOR v2 — LOOP ATIVADO ===")
    print(f"Monitorando arquivo de trades: {trades_path}")
    print(f"Salvando relatório em: {output_path}")
    print("Pressione CTRL + C para parar.\n")

    risk_engine = RiskEngineV2(starting_capital=starting_capital)

    while True:
        try:
            trades_df = load_trades_csv(trades_path)

            if trades_df is not None and not trades_df.empty:
                # AQUI É A ASSINATURA CORRETA
                risk_report = risk_engine.process_trades(trades_df)

                # Salvar JSON
                with open(output_path, "w") as f:
                    json.dump(risk_report, f, indent=4)

            else:
                # Criar relatório vazio caso não haja trades
                empty_report = {
                    "status": "no_trades",
                    "capital": starting_capital,
                    "pnl": 0,
                    "winrate": 0,
                    "total_trades": 0,
                    "timestamp": time.time()
                }
                with open(output_path, "w") as f:
                    json.dump(empty_report, f, indent=4)

            time.sleep(interval)

        except KeyboardInterrupt:
            print("\n[RISK v2] Loop interrompido manualmente.")
            break

        except Exception as e:
            print(f"[RISK v2] ❌ ERRO NO LOOP: {e}")
            time.sleep(interval)


def main():
    parser = argparse.ArgumentParser(description="MK0 Risk Monitor v2 - Loop Contínuo")

    parser.add_argument("--trades", required=True, help="Caminho para o CSV de trades")
    parser.add_argument("--starting-capital", type=float, required=True, help="Capital inicial")
    parser.add_argument("--output", required=True, help="Arquivo JSON de saída")
    parser.add_argument("--interval", type=int, default=5, help="Intervalo entre ciclos")

    args = parser.parse_args()

    run_risk_loop(
        trades_path=args.trades,
        output_path=args.output,
        starting_capital=args.starting_capital,
        interval=args.interval
    )


if __name__ == "__main__":
    main()
