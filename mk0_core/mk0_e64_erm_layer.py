from typing import Dict, Any


def compute_e64_erm_layer(e60: Dict[str, Any],
                          e61: Dict[str, Any],
                          e62: Dict[str, Any],
                          e63: Dict[str, Any]) -> Dict[str, Any]:
    """
    E64 — ERM Layer (Evolution Response Modulation)

    Camada responsável por:
    - Modulação da resposta evolutiva
    - Vetores de ação (stability, exploration, convergence)
    - Escalas de parâmetros para E65+
    """

    robustness = e60.get("robustness", 0.75)
    stability_score = e62.get("stability_score", 0.65)
    adaptive_gradient = e61.get("adaptive_gradient", 0.10)

    preferred_horizon = e63.get("preferred_horizon", "long")
    structural_tension = e63.get("structural_tension", 0.10)

    # Modo de resposta
    if structural_tension > 0.12:
        response_mode = "protective"
        adj_factor = 0.40
    elif structural_tension < 0.07:
        response_mode = "open"
        adj_factor = 0.18
    else:
        response_mode = "neutral"
        adj_factor = 0.27

    # Action vector
    action_vector = {
        "stability_push": 0.38 * adj_factor,
        "exploration_push": 0.24 * adj_factor,
        "convergence_push": 0.38 * adj_factor
    }

    # Param scalars
    param_scalars = {
        "stability_scale": 1.0 + (action_vector["stability_push"] * 0.75),
        "exploration_scale": 1.0 - (action_vector["exploration_push"] * 0.35),
        "convergence_scale": 1.0 + (action_vector["convergence_push"] * 0.90)
    }

    return {
        "status": "ok",
        "robustness": robustness,
        "stability_score": stability_score,
        "adaptive_gradient": adaptive_gradient,
        "preferred_horizon": preferred_horizon,
        "structural_tension": structural_tension,
        "response_mode": response_mode,
        "adjustment_strength": adj_factor,
        "action_vector": action_vector,
        "param_scalars": param_scalars
    }


__all__ = ["compute_e64_erm_layer"]
