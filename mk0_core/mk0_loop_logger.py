#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Mk0 — Evolution Engine Loop Logger
Registra automaticamente cada ciclo de evolução em arquivos JSON organizados.
"""

import json
import time
import os
from datetime import datetime
from mk0_core.mk0_evolution_engine import Mk0EvolutionEngine


def ensure_log_directory():
    """
    Garante que a pasta de logs existe.
    """
    log_dir = "/root/mark0/mark0_beta_clean/logs/evolution_loop"
    os.makedirs(log_dir, exist_ok=True)
    return log_dir


def save_cycle_log(data: dict, log_dir: str, cycle: int):
    """
    Salva cada ciclo em um JSON individual:
    Exemplo: cycle_00001.json
    """
    filename = f"log_cycle_{cycle:06d}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    path = os.path.join(log_dir, filename)

    try:
        with open(path, "w") as f:
            json.dump(data, f, indent=4)
        print(f"[LOG] ✔ Ciclo {cycle} salvo em: {path}")
    except Exception as e:
        print(f"[ERRO AO SALVAR LOG DO CICLO {cycle}]: {e}")


def main_loop():
    """
    Loop infinito de evolução + logging automático.
    """
    print("[LOGGER] Iniciando loop evolutivo com logging automático…")

    eng = Mk0EvolutionEngine(num_labs=5)
    log_dir = ensure_log_directory()

    cycle = 1

    while True:
        try:
            result = eng.run_evolution_cycle()
            score = result["cycle"]["score"]

            print(f"[CICLO {cycle}] SCORE={score:.4f}")

            # salva log
            save_cycle_log(result, log_dir, cycle)

        except Exception as e:
            print(f"[ERRO NO CICLO {cycle}]: {e}")

        cycle += 1

        # evita sobrecarregar a máquina
        time.sleep(0.3)


if __name__ == "__main__":
    main_loop()
