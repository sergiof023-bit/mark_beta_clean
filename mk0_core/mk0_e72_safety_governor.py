from typing import Dict, Any


def compute_e72_safety_governor(e70: Dict[str, Any], e71: Dict[str, Any]) -> Dict[str, Any]:
    """
    E72 — Safety Governor / Evolution Brake

    Usa os sinais do E71 e o estado do E70 para limitar ou liberar
    a evolução (exploração/mutação/gradiente) de acordo com o risco.
    """

    dynamic_weights = dict(e70.get("dynamic_weights", {}))
    original_weights = dict(dynamic_weights)

    signals = e71.get("signals", {})
    meta_profile = e71.get("meta_profile", {})
    kernel_snapshot = e71.get("kernel_snapshot", {})

    should_slow = bool(signals.get("should_slow_down", False))
    can_push_expl = bool(signals.get("can_push_exploration", False))

    risk_band = meta_profile.get("risk_band", "moderate")
    tempo = meta_profile.get("tempo", "balanced")
    evolution_style = meta_profile.get("evolution_style", "unknown_style")

    stability_w = float(dynamic_weights.get("stability_w", 0.48))
    exploration_w = float(dynamic_weights.get("exploration_w", 0.20))
    convergence_w = float(dynamic_weights.get("convergence_w", 0.32))
    gradient_boost = float(dynamic_weights.get("gradient_boost", 0.80))
    mutation_rate = float(dynamic_weights.get("mutation_rate", 0.08))

    safety_mode = "neutral"
    reasons = []

    # Caso 1 — risco alto → frear evolução
    if should_slow:
        safety_mode = "brake"
        reasons.append("high_risk_slowdown")

        exploration_w *= 0.60
        mutation_rate *= 0.50
        gradient_boost *= 0.85

    # Caso 2 — risco baixo → abrir exploração
    elif can_push_expl:
        safety_mode = "open"
        reasons.append("low_risk_exploration_boost")

        exploration_w *= 1.15
        mutation_rate *= 1.10

    # Clamps obrigatórios
    exploration_w = max(0.05, min(0.40, exploration_w))
    stability_w = max(0.30, min(0.60, stability_w))
    convergence_w = max(0.20, min(0.45, convergence_w))
    mutation_rate = max(0.01, min(0.12, mutation_rate))
    gradient_boost = max(0.50, min(1.10, gradient_boost))

    dynamic_weights.update({
        "stability_w": stability_w,
        "exploration_w": exploration_w,
        "convergence_w": convergence_w,
        "gradient_boost": gradient_boost,
        "mutation_rate": mutation_rate,
    })

    return {
        "status": "ok",
        "safety_mode": safety_mode,
        "reasons": reasons,
        "risk_band": risk_band,
        "tempo": tempo,
        "evolution_style": evolution_style,
        "kernel_snapshot": kernel_snapshot,
        "original_weights": original_weights,
        "adjusted_weights": dynamic_weights,
    }
