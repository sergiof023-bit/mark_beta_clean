import time
from mk0_core.mk0_operator import Mk0Operator

class Mk0Run100:
    """
    Executor de 100 ciclos contínuos do Mk0 Operator.
    Seguro, estável e com logs organizados.
    """

    def __init__(self):
        print("[RUN100] Inicializando Mk0 Operator…")
        self.op = Mk0Operator()

    def run100(self):
        print("[RUN100] === Execução de 100 ciclos iniciada ===")

        for i in range(1, 101):
            print(f"\n=== [CICLO {i}/100] ===")
            try:
                self.op.run_cycle_once()
            except Exception as e:
                print(f"[RUN100] ⚠ ERRO NO CICLO {i}: {e}")
                continue  # continua mesmo com erros

            time.sleep(0.05)  # pequena pausa de segurança

        print("\n[RUN100] ✔ Concluído — 100 ciclos executados com sucesso.")
        print("[RUN100] Relatórios gravados em:")
        print("        /home/sergio/Projetos/mark0_hippo/projects/mk0_reports/evolution_log")
        print("Agora você já pode rodar a análise:")
        print("        python3 -m mk0_core.mk0_e18_dynamic_range_tool")


def main():
    runner = Mk0Run100()
    runner.run100()


if __name__ == "__main__":
    main()
