from typing import Dict, Any


def compute_e63_hdf_layer(e60: Dict[str, Any], e61: Dict[str, Any], e62: Dict[str, Any]) -> Dict[str, Any]:
    """
    E63 — Horizon Distribution Framework (HDF)

    Gera:
    - horizon_weights (short / mid / long)
    - preferred_horizon
    - structural_tension
    - evolution_bias
    """

    robustness = e60.get("robustness", 0.75)
    stability_score = e62.get("stability_score", 0.65)
    adaptive_gradient = e61.get("adaptive_gradient", 0.10)

    # Distribuição dos horizontes (antes da normalização)
    horizon_weights = {
        "short": 0.17 + (adaptive_gradient * 0.002),
        "mid":   0.37 + (adaptive_gradient * 0.001),
        "long":  0.46 - (adaptive_gradient * 0.003)
    }

    # Normalização
    total = sum(horizon_weights.values())
    for k in horizon_weights:
        horizon_weights[k] /= total

    # Horizonte preferido
    preferred_horizon = max(horizon_weights, key=lambda k: horizon_weights[k])

    # Tensão estrutural = diferença entre estabilidade e robustez
    structural_tension = abs(stability_score - robustness) * 0.18

    # Evolution bias
    evolution_bias = {
        "stability_bias": 0.38 + (stability_score * 0.01),
        "exploration_bias": 0.23 + (adaptive_gradient * 0.02),
        "convergence_bias": 0.38 + (robustness * 0.005)
    }

    return {
        "status": "ok",
        "robustness": robustness,
        "stability_score": stability_score,
        "adaptive_gradient": adaptive_gradient,
        "horizon_weights": horizon_weights,
        "preferred_horizon": preferred_horizon,
        "structural_tension": structural_tension,
        "evolution_bias": evolution_bias
    }


__all__ = ["compute_e63_hdf_layer"]
