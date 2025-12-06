"""
MK0 COMMANDER — Interface interativa do Mark Zero.
Permite executar: calibrar, pipeline, ciclo, seed, backtest, validar, papel, status, sair
"""

from mk0_core.brain import Mk0Brain
from mk0_core.io_layer import Mk0IO
from mk0_core.knowledge import Mk0KnowledgeBase
from mk0_core.security import Mk0Security
from mk0_core.integration.mk1_pipeline import Mk1Pipeline
from mk0_core.veronico_seed.veronico_bootloader import boot_veronico_seed
from mk0_core.elz.lz_boot import boot_lz_seed


def run_commander():
    print("\n=== MK0 COMMANDER — ONLINE ===")
    print("Digite um comando. (Ex: calibrar, pipeline, ciclo, seed, backtest, validar, papel, status, sair)\n")

    # Inicializa componentes principais
    io = Mk0IO()
    kb = Mk0KnowledgeBase()
    sec = Mk0Security()
    brain = Mk0Brain(io, kb, sec)
    pipeline = Mk1Pipeline(mk1_root="/home/sergio/Projetos/mark1_2/mark1_v2")

    while True:
        cmd = input("mk0> ").strip().lower()

        if cmd in ("sair", "exit", "quit"):
            print("Encerrando MK0 Commander...")
            break

        elif cmd == "status":
            print("→ Status do Verônico seed:")
            print(boot_veronico_seed())

            print("\n→ Status do ELZ seed:")
            print(boot_lz_seed())

        elif cmd == "seed":
            print("→ Inicializando seeds...")
            print("Verônico:", boot_veronico_seed())
            print("ELZ:", boot_lz_seed())

        elif cmd == "calibrar":
            print("→ Gerando plano de calibração...")
            plano = brain.criar_plano_calibracao("mk1_alpha", "standard")
            print(plano)

        elif cmd == "pipeline":
            print("→ Executando MK1 Pipeline...")
            result = pipeline.run_pipeline()
            print(result)

        elif cmd == "ciclo":
            print("→ Executando ciclo completo (calibração + validação + exportação)...")
            result = pipeline.run_cycle()
            print(result)

        elif cmd == "backtest":
            print("→ Executando backtest rápido...")
            print(pipeline.run_backtest())

        elif cmd == "validar":
            print("→ Validando melhor estratégia salva...")
            print(pipeline.run_validation())

        elif cmd == "papel" or cmd == "paper" or cmd == "papertrading":
            print("→ Iniciando paper trading...")
            print(pipeline.run_paper_trading())

        else:
            print(f"Comando não reconhecido: {cmd}")


def main():
    run_commander()


if __name__ == "__main__":
    main()
