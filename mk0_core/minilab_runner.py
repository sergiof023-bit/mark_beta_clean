import sys
import os

# Garantir que o Python veja a pasta raiz do projeto Mark Zero
ROOT_DIR = "/home/sergio/Projetos/mark0_hippo"
if ROOT_DIR not in sys.path:
    sys.path.append(ROOT_DIR)

from mk0_core.mk0_evolution_engine import Mk0EvolutionEngine

def run_minilab_simulation(num_labs=5, cycles=20):
    print(f"\n[MINI-LAB] Iniciando simulação com {num_labs} MiniLabs por {cycles} ciclos...\n")

    eng = Mk0EvolutionEngine(num_labs=num_labs)

    for i in range(cycles):
        result = eng.run_evolution_cycle()
        score = result.get("score", None)

        if score is None:
            print(f"[CICLO {i+1}] score=None (ciclo preparatório ou sem retorno)")
        else:
            print(f"[CICLO {i+1}] score={score:.4f}")

    print("\n[MINI-LAB] Simulação concluída.\n")


if __name__ == "__main__":
    run_minilab_simulation(num_labs=5, cycles=20)
