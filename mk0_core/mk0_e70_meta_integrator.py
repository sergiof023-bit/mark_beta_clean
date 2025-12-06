from typing import Dict, Any


def compute_e70_meta_integrator(
    e67: Dict[str, Any],
    e68: Dict[str, Any],
    e69: Dict[str, Any]
) -> Dict[str, Any]:
    """
    E70 — Meta Integrator Layer

    Combina:
    - E67 (elasticidade)
    - E68 (kernel phase)
    - E69 (kernel weights)

    Responsável por gerar:
    - kernel_health
    - coherence
    - evolution_mode
    - readiness integrada
    """

    elasticity = e67.get("elasticity_index", 0.80)
    phase = e68.get("phase", "neutral_calm")
    readiness = e68.get("readiness", 0.75)
    risk = e68.get("risk", 0.20)

    stability_w = e69.get("weights", {}).get("stability_w", 0.48)
    exploration_w = e69.get("weights", {}).get("exploration_w", 0.24)
    convergence_w = e69.get("weights", {}).get("convergence_w", 0.32)

    # Kernel health = combinação linear estável
    kernel_health = (
        (elasticity * 0.40) +
        (readiness * 0.45) +
        ((1 - risk) * 0.15)
    )

    # Coerência estrutural
    coherence = (
        (stability_w * 0.40) +
        (convergence_w * 0.35) +
        (exploration_w * 0.25)
    )

    # Modo evolutivo baseado na fase + elasticidade
    if phase == "precision_stabilization":
        evolution_mode = "conservative_evolution"
    elif phase == "expansion_alignment":
        evolution_mode = "adaptive_evolution"
    else:
        evolution_mode = "neutral_evolution"

    return {
        "status": "ok",
        "health": kernel_health,
        "coherence": coherence,
        "risk": risk,
        "readiness": readiness,
        "kernel_mode": e67.get("kernel_mode", "adaptive_balance"),
        "kernel_phase": phase,
        "kernel_health": kernel_health,
        "elasticity": elasticity,
        "upgrade_signal": e67.get("upgrade_signal", 0),
        "improvement": e67.get("difference", 0),
        "evolution_mode": evolution_mode,
        "dynamic_weights": {
            "stability_w": stability_w,
            "exploration_w": exploration_w,
            "convergence_w": convergence_w,
            "elasticity_boost": e69.get("weights", {}).get("elasticity_boost", 0.8),
            "gradient_boost": e69.get("weights", {}).get("gradient_boost", 0.8),
            "mutation_rate": e69.get("weights", {}).get("mutation_rate", 0.08),
        }
    }


__all__ = ["compute_e70_meta_integrator"]
