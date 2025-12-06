from typing import Dict, Any


def compute_e67_elastic_matrix(e66: Dict[str, Any]) -> Dict[str, Any]:
    """
    E67 — Elastic Matrix
    Baseado no feedback do E66, calcula:
    - elasticidade
    - upgrade signal
    - kernel mode
    - pesos elásticos
    """

    difference = e66.get("difference", 0.0)
    effective_adj = e66.get("effective_adjustment", 0.0)

    # Elasticidade é inversamente proporcional ao stress (difference negativa)
    elasticity = 0.85 + (effective_adj * -2.0)
    elasticity = max(0.1, min(1.0, elasticity))

    # Sinal de upgrade
    upgrade_signal = 1 if difference < 0 else 0

    # Kernel Mode
    kernel_mode = "aggressive_growth" if difference < 0 else "adaptive_balance"

    # Pesos elásticos
    stability_weight = 0.34 + (effective_adj * -1.2)
    exploration_weight = 0.10 + (effective_adj * 0.8)
    convergence_weight = 0.27 + (effective_adj * -0.5)

    return {
        "status": "ok",
        "elasticity_index": elasticity,
        "upgrade_signal": upgrade_signal,
        "difference": difference,
        "effective_adjustment": effective_adj,
        "kernel_mode": kernel_mode,
        "elastic_weights": {
            "stability_weight": stability_weight,
            "exploration_weight": exploration_weight,
            "convergence_weight": convergence_weight,
        },
    }
