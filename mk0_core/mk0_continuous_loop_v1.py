import time
import traceback
from datetime import datetime
from pathlib import Path

from .mk0_operator import Mk0Operator


class Mk0ContinuousLoop:
    """
    Mk0 Continuous Loop — E40
    Loop evolutivo contínuo alinhado com:
    - Mk0Operator E35–E40
    - Mk0Brain E35
    - Score-aware evolution
    - Proposal-aware adjustments
    - Evolution Maps
    """

    def __init__(self, interval=5):
        self.interval = interval
        self.operator = Mk0Operator()

        print("=== MK0 — CONTINUOUS LOOP (E40) INICIALIZADO ===")
        print(f"Intervalo entre ciclos: {self.interval} segundos")

    def log_error(self, error_text):
        """Registra erros críticos do ciclo."""
        ts = datetime.now().strftime("%Y%m%d")
        log_dir = Path("/home/sergio/Projetos/mark0_hippo/projects/mk0_reports/loop_logs")
        log_dir.mkdir(parents=True, exist_ok=True)

        log_file = log_dir / f"error_{ts}.log"
        with open(log_file, "a") as f:
            f.write(error_text + "\n\n")

        print(f"[MK0 LOOP] ❌ Erro registrado no arquivo: {log_file}")

    def start(self):
        print("=== MK0 — LOOP CONTÍNUO ATIVADO (E40) ===")

        while True:
            try:
                result = self.operator.run_cycle_once()

                # Exibir resumo do ciclo
                if isinstance(result, dict):
                    cid = result.get("cycle_id")
                    score = result.get("score")
                    print(f"[CYCLE {cid}] Score={score}")

            except Exception as e:
                error_text = (
                    "=== ERRO NO CICLO (E40) ===\n"
                    f"Hora: {datetime.now()}\n"
                    f"Erro: {str(e)}\n"
                    f"TRACEBACK:\n{traceback.format_exc()}"
                )
                self.log_error(error_text)
                print("[MK0 LOOP] Reiniciando ciclo…")

            time.sleep(self.interval)


# ============================================================
# Entrada direta do módulo
# ============================================================
if __name__ == "__main__":
    loop = Mk0ContinuousLoop(interval=5)
    loop.start()
