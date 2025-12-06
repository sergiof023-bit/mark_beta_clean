import time
from mk0_core.mk0_operator import Mk0Operator

def main():
    print("\n[MK0 RUN20] Iniciando execução de 20 ciclos...\n")
    op = Mk0Operator()

    for i in range(1, 21):
        print(f"\n=== [CICLO {i}/20] ===")
        try:
            op.run_cycle_once()
        except Exception as e:
            print(f"[ERRO] Ciclo {i} interrompido: {e}")
            break

        time.sleep(0.5)  # pequena pausa para garantir escrita dos logs

    print("\n[MK0 RUN20] Concluído.\n")

if __name__ == "__main__":
    main()
