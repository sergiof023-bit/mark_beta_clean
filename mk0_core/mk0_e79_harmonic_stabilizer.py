from typing import Dict, Any
import math


def compute_e79_harmonic_stabilizer(
    e75: Dict[str, Any],
    e76: Dict[str, Any],
    e77: Dict[str, Any],
    e78: Dict[str, Any],
) -> Dict[str, Any]:
    """
    E79 — Harmonic Stabilizer (Estabilização Harmônica Final)

    FUNÇÕES:
      • Harmoniza estabilidade, damping, saturação e meta-convergência.
      • Evita picos e quedas bruscas em longos ciclos evolutivos.
      • Cria o “Harmonic Stability Index (HSI)”.
      • Ajusta cargas internas antes do E80.
      • Define se o sistema pode entrar em ciclos longos ("safe_long_cycles").

    Este módulo fecha a parte de ESTABILIDADE antes do E80 selar o ciclo.
    """

    # ============================
    # CAPTURA DOS VALORES INTERNOS
    # ============================
    consolidated_stability = e75.get("consolidated_stability", 0.60)
    volatility = e75.get("volatility_index", 0.30)

    saturation_index = e76.get("saturation_index", 0.15)
    damping_factor = e76.get("damping_factor", 0.10)

    cycle_gain = e77.get("cycle_gain", 0.85)
    gain_scale = e77.get("final_cycle_gain_scale", 0.85)

    meta_conv_index = e78.get("meta_convergence_index", 0.70)
    safe_window = e78.get("safe_evolution_window", 0.60)
    sync_factor = e78.get("cycle_sync_factor", 0.85)

    # ============================
    # HARMONIC STABILITY INDEX (HSI)
    # ============================
    stability_component = consolidated_stability * 0.45
    damping_component = (1 - damping_factor) * 0.20
    saturation_component = (1 - saturation_index) * 0.20
    meta_component = meta_conv_index * 0.15

    HSI = stability_component + damping_component + saturation_component + meta_component

    # Limites finais
    HSI = max(0.20, min(HSI, 1.00))

    # ============================
    # HARMONIC BALANCE SIGNAL
    # ============================
    harmonic_signal = (
        HSI
        - (volatility * 0.20)
        + (safe_window * 0.15)
        - (saturation_index * 0.10)
        + (sync_factor * 0.20)
    )

    harmonic_signal = max(0.10, min(harmonic_signal, 1.00))

    # ============================
    # DETERMINAR MODO HARMÔNICO
    # ============================
    if HSI > 0.80:
        harmonic_mode = "high_harmony"
    elif HSI > 0.65:
        harmonic_mode = "balanced_harmony"
    elif HSI > 0.50:
        harmonic_mode = "transitional_harmony"
    else:
        harmonic_mode = "low_harmony"

    # ============================
    # DEFINIR SAFE LONG CYCLES
    # ============================
    safe_long_cycles = (
        HSI > 0.60
        and saturation_index < 0.40
        and volatility < 0.40
        and harmonic_signal > 0.55
    )

    # ============================
    # CYCLE DAMPING ADJUST
    # ============================
    cycle_damping_adjust = (
        (1 - volatility) * 0.30 +
        (1 - saturation_index) * 0.30 +
        HSI * 0.40
    )

    cycle_damping_adjust = max(0.30, min(cycle_damping_adjust, 1.10))

    # ============================
    # SAÍDA FINAL DO E79
    # ============================
    return {
        "status": "ok",
        "harmonic_stability_index": HSI,
        "harmonic_signal": harmonic_signal,
        "harmonic_mode": harmonic_mode,
        "cycle_damping_adjust": cycle_damping_adjust,
        "safe_long_cycles": safe_long_cycles,
        "inputs": {
            "consolidated_stability": consolidated_stability,
            "volatility": volatility,
            "saturation_index": saturation_index,
            "damping_factor": damping_factor,
            "cycle_gain": cycle_gain,
            "gain_scale": gain_scale,
            "meta_conv_index": meta_conv_index,
            "safe_window": safe_window,
            "sync_factor": sync_factor,
        }
    }
