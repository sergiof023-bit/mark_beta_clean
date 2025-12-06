from typing import Dict, Any


def compute_e78_meta_convergence_balancer(
    e74: Dict[str, Any],
    e75: Dict[str, Any],
    e76: Dict[str, Any],
    e77: Dict[str, Any]
) -> Dict[str, Any]:
    """
    E78 — Meta Convergence Balancer

    Este módulo tem 3 funções principais:

    1. Rebalancear convergência global (E74) usando métricas internas.
    2. Ajustar estabilidade integrada (E75) para evitar overshoot.
    3. Sincronizar ganho evolutivo (E77) com damping/saturation (E76).

    Ele determina:
        • meta_convergence_index
        • convergence_mode
        • cycle_sync_factor
        • meta_balance_signal
        • safe_evolution_window

    Este módulo é essencial porque estabiliza o comportamento do Mk0 em
    ciclos rápidos, impedindo instabilidades cumulativas.
    """

    # ============================
    # • Extração das métricas
    # ============================
    global_conv = e74.get("global_convergence", 0.65)
    drift = e74.get("drift_level", 0.30)
    supervision_signal = e74.get("global_supervision_signal", 0.0)

    consolidated_stability = e75.get("consolidated_stability", 0.60)
    volatility = e75.get("volatility_index", 0.30)

    saturation_index = e76.get("saturation_index", 0.10)
    damping_factor = e76.get("damping_factor", 0.10)

    cycle_gain = e77.get("cycle_gain", 0.80)
    final_cycle_gain_scale = e77.get("final_cycle_gain_scale", 0.85)

    # ============================
    # • Determinar modo de convergência
    # ============================
    if global_conv > 0.80:
        conv_mode = "tight_convergence"
    elif global_conv > 0.65:
        conv_mode = "stable_convergence"
    elif global_conv > 0.50:
        conv_mode = "loose_convergence"
    else:
        conv_mode = "weak_convergence"

    # ============================
    # • Cálculo do meta convergence index
    # ============================
    meta_conv_index = (
        (global_conv * 0.50) +
        (consolidated_stability * 0.30) +
        ((1 - volatility) * 0.10) +
        ((1 - drift) * 0.10)
    )

    # ============================
    # • Ajustes baseados em saturação
    # ============================
    if saturation_index > 0.55:
        saturation_mode = "overloaded"
        meta_conv_index *= 0.75
    elif saturation_index > 0.30:
        saturation_mode = "pressured"
        meta_conv_index *= 0.90
    else:
        saturation_mode = "normal"

    # ============================
    # • Sincronização global do ciclo evolutivo
    # ============================
    sync_factor = (
        (cycle_gain * 0.50) +
        (final_cycle_gain_scale * 0.50)
    )

    # Limites
    if sync_factor > 1.10:
        sync_factor = 1.10
    if sync_factor < 0.65:
        sync_factor = 0.65

    # ============================
    # • Determinar safe evolution window
    # ============================
    safe_evolution_window = (
        meta_conv_index * 0.60 +
        (1 - volatility) * 0.40
    )

    # Normalizar
    if safe_evolution_window > 1.0:
        safe_evolution_window = 1.0
    if safe_evolution_window < 0.20:
        safe_evolution_window = 0.20

    # ============================
    # • Sinal meta de balanço
    # ============================
    meta_balance_signal = (
        meta_conv_index -
        (drift * 0.25) +
        (supervision_signal * 0.10)
    )

    return {
        "status": "ok",
        "meta_convergence_index": meta_conv_index,
        "convergence_mode": conv_mode,
        "saturation_mode": saturation_mode,
        "cycle_sync_factor": sync_factor,
        "safe_evolution_window": safe_evolution_window,
        "meta_balance_signal": meta_balance_signal,
        "inputs": {
            "global_convergence": global_conv,
            "drift_level": drift,
            "supervision_signal": supervision_signal,
            "consolidated_stability": consolidated_stability,
            "volatility": volatility,
            "saturation_index": saturation_index,
            "damping_factor": damping_factor,
            "cycle_gain": cycle_gain,
            "final_cycle_gain_scale": final_cycle_gain_scale,
        }
    }
