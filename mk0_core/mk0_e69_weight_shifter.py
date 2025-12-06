from typing import Dict, Any


def compute_e69_weight_shifter(e67: Dict[str, Any], e68: Dict[str, Any]) -> Dict[str, Any]:
    """
    E69 — Weight Shifter

    Ajusta pesos de estabilidade / exploração / convergência
    com base em:
    - fase do kernel (E68)
    - elasticidade (E67)
    - readiness e risco (E68)
    """

    elasticity = e67.get("elasticity_index", 0.8)
    readiness = e68.get("readiness", 0.75)
    risk = e68.get("risk", 0.15)
    kernel_phase = e68.get("phase", "neutral_calm")

    # Pesos básicos
    stability_w = 0.48
    exploration_w = 0.18
    convergence_w = 0.34

    # Modulação por fase
    if kernel_phase == "precision_stabilization":
        stability_w += 0.08
        exploration_w -= 0.03
        convergence_w += 0.05

    elif kernel_phase == "expansion_alignment":
        exploration_w += 0.06
        convergence_w -= 0.02

    # Modulação por elasticidade
    elasticity_boost = elasticity * 0.92

    # Modulação por readiness
    gradient_boost = 0.60 + (readiness * 0.27)

    # Taxa de mutação (core evolutivo)
    mutation_rate = 0.05 + (elasticity * 0.04)

    return {
        "status": "ok",
        "kernel_phase": kernel_phase,
        "weights": {
            "stability_w": stability_w,
            "exploration_w": exploration_w,
            "convergence_w": convergence_w,
            "elasticity_boost": elasticity_boost,
            "gradient_boost": gradient_boost,
            "mutation_rate": mutation_rate,
        },
        "inputs": {
            "elasticity": elasticity,
            "readiness": readiness,
            "risk": risk,
        },
    }
