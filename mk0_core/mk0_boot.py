"""
mk0_boot.py — Inicialização oficial do MK0 Core.

Este script instancia o núcleo do Mark Zero, valida que tudo carrega
corretamente e executa testes básicos:
- carregar seeds (Veronico + ELZ)
- montar um plano de calibração
- montar um plano de construção de módulo
"""

from __future__ import annotations

from mk0_core.brain import Mk0Brain
from mk0_core.io_layer import Mk0IO
from mk0_core.knowledge import Mk0KnowledgeBase
from mk0_core.security import Mk0Security
from mk0_core.modules import (
    Mk0Builder,
    Mk0Calibration,
    Mk0Orchestrator,
)

from mk0_core.veronico_seed.veronico_bootloader import veronico_boot
from mk0_core.elz.lz_boot import lz_boot


def main():
    print("\n=== MK0 CORE — BOOT TEST ===")

    # --- Instanciar núcleo ---
    io = Mk0IO()
    knowledge = Mk0KnowledgeBase()
    security = Mk0Security()

    brain = Mk0Brain(io=io, knowledge=knowledge, security=security)
    builder = Mk0Builder(io=io, security=security)
    calib = Mk0Calibration(io=io)
    orch = Mk0Orchestrator(brain=brain, builder=builder, calibration=calib, io=io)

    print("\n→ Núcleo inicializado com sucesso.")

    # --- Teste: Boot do Verônico ---
    print("\n→ Boot do Verônico (seed):")
    print(veronico_boot())

    # --- Teste: Boot do ELIZENA ---
    print("\n→ Boot do ELZ (seed):")
    print(lz_boot())

    # --- Teste: plano de calibração ---
    print("\n→ Gerando plano de calibração (MK1 Alpha, modo 'standard'):")
    plan1 = brain.plan_calibration("mk1_alpha", mode="standard")
    for step in plan1.steps:
        print(f" - {step.name}: {step.description}")

    # --- Teste: plano de construção de módulo ---
    print("\n→ Gerando plano de construção de módulo (trading_strategy):")
    plan2 = brain.plan_build_module("trading_strategy")
    for step in plan2.steps:
        print(f" - {step.name}: {step.description}")

    # --- Teste: usar o Orchestrator ---
    print("\n→ Pipeline de calibração via Orchestrator:")
    summary = orch.run_trading_calibration_pipeline(
        strategy_name="mk1_alpha",
        mode="fast_test"
    )
    print(summary)

    print("\n=== MK0 CORE BOOT FINALIZADO ===\n")


if __name__ == "__main__":
    main()
