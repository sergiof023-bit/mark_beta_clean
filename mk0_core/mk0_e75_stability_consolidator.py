from typing import Dict, Any


def compute_e75_stability_consolidator(
    e74: Dict[str, Any],
    e73: Dict[str, Any],
    e72: Dict[str, Any],
    e71: Dict[str, Any],
) -> Dict[str, Any]:
    """
    E75 — Stability Consolidator

    Consolida:
    - Supervisão global (E74)
    - Pressão evolutiva (E73)
    - Safety Governor (E72)
    - Horizonte estratégico (E71)

    Resultado:
    - estabilidade consolidada
    - volatilidade
    - fase de estabilidade
    - recomendações de tempo de ciclo
    """

    pressure = e73.get("final_pressure", 0.45)
    global_convergence = e74.get("global_convergence", 0.60)
    drift_level = e74.get("drift_level", 0.30)
    safety_mode = e72.get("safety_mode", "normal")
    risk_band = e72.get("risk_band", e71.get("risk_band", "stable"))

    structural_tension = e71.get("horizon", {}).get("structural_tension", 0.10)

    # Consolidated stability
    consolidated_stability = (
        (global_convergence * 0.45) +
        ((1 - drift_level) * 0.30) +
        ((1 - pressure) * 0.15) +
        ((1 - structural_tension) * 0.10)
    )

    # Volatility
    volatility_index = (
        (drift_level * 0.55) +
        (pressure * 0.25) +
        (structural_tension * 0.20)
    )

    # Stability phase
    if consolidated_stability > 0.72:
        stability_phase = "high_stability"
    elif consolidated_stability > 0.50:
        stability_phase = "transitional_stability"
    else:
        stability_phase = "low_stability"

    # Cycle tempo recommendation
    if risk_band == "critical" or safety_mode == "brake":
        recommended_cycle_tempo = "slow"
    elif stability_phase == "high_stability":
        recommended_cycle_tempo = "fast"
    else:
        recommended_cycle_tempo = "normal"

    return {
        "status": "ok",
        "consolidated_stability": consolidated_stability,
        "volatility_index": volatility_index,
        "stability_phase": stability_phase,
        "recommended_cycle_tempo": recommended_cycle_tempo,

        "supervisor_mode": e74.get("supervisor_mode", "normal_convergence"),
        "pressure_mode": e73.get("evolution_mode", "balanced_mode"),
        "final_pressure": pressure,
        "global_convergence": global_convergence,
        "drift_level": drift_level,
        "smoothing_factor": e74.get("smoothing_factor", 0.25),
        "global_supervision_signal": e74.get("global_supervision_signal", 0.0),
        "improvement": e74.get("improvement", 0.0),

        "flags": ["strong_smoothing_active"] if e74.get("smoothing_factor", 0) > 0.22 else [],

        "inputs": {
            "health": e74.get("inputs", {}).get("health", 0.80),
            "coherence": e74.get("inputs", {}).get("coherence", 0.75),
            "risk": e73.get("inputs", {}).get("risk", 0.40),
            "readiness": e73.get("inputs", {}).get("readiness", 0.75),
        }
    }


__all__ = ["compute_e75_stability_consolidator"]
