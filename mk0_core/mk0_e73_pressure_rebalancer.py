from typing import Dict, Any


def compute_e73_pressure_rebalancer(
    e70: Dict[str, Any],
    e71: Dict[str, Any],
    e72: Dict[str, Any],
) -> Dict[str, Any]:
    """
    E73 — Evolution Pressure Matrix

    Recalibra a pressão evolutiva total baseada em:
    - Estado meta-evolutivo do kernel (E70)
    - Perfil dimensional e sinais (E71)
    - Governança de segurança (E72)
    """

    # Pesos atuais (após o Safety Governor — E72)
    adjusted = e72.get("adjusted_weights", {})
    stability_w = float(adjusted.get("stability_w", 0.50))
    exploration_w = float(adjusted.get("exploration_w", 0.22))
    convergence_w = float(adjusted.get("convergence_w", 0.32))
    mutation_rate = float(adjusted.get("mutation_rate", 0.07))
    gradient_boost = float(adjusted.get("gradient_boost", 0.80))

    # Dados globais do kernel (E70)
    kernel_health = float(e70.get("health", 0.85))
    risk = float(e70.get("risk", 0.15))
    readiness = float(e70.get("readiness", 0.80))
    elasticity = float(e70.get("elasticity", 0.80))

    signals = e71.get("signals", {})
    should_slow = bool(signals.get("should_slow_down", False))
    can_push_expl = bool(signals.get("can_push_exploration", False))

    # Pressão evolutiva base (sem freios)
    base_pressure = (
        (readiness * 0.40) +
        (elasticity * 0.35) +
        ((1.0 - min(risk, 1.0)) * 0.25)
    )

    # Modificador de pressão (freio/aceleração)
    pressure_modifier = 1.0

    if should_slow:
        pressure_modifier *= 0.65  # reduz pressão evolutiva
    elif can_push_expl:
        pressure_modifier *= 1.18  # acelera
    else:
        pressure_modifier *= 1.0   # neutro

    final_pressure = base_pressure * pressure_modifier

    # Clamps
    final_pressure = max(0.25, min(1.35, final_pressure))

    # Estilo evolutivo final
    if final_pressure < 0.45:
        evolution_mode = "slow_safe_mode"
    elif final_pressure < 0.95:
        evolution_mode = "balanced_mode"
    else:
        evolution_mode = "accelerated_mode"

    # Pequena adaptação dos pesos conforme pressão
    # (sem sobrescrever o que o E72 já decidiu)
    pressure_factor = final_pressure - 0.75  # centro neutro ~0.75

    adj_exploration = exploration_w + (pressure_factor * 0.08)
    adj_mutation = mutation_rate + (pressure_factor * 0.04)

    # Clamps finais
    adj_exploration = max(0.05, min(0.40, adj_exploration))
    adj_mutation = max(0.01, min(0.12, adj_mutation))

    adjusted_matrix = {
        "stability_w": stability_w,
        "exploration_w": adj_exploration,
        "convergence_w": convergence_w,
        "mutation_rate": adj_mutation,
        "gradient_boost": gradient_boost,
    }

    return {
        "status": "ok",
        "raw_base_pressure": base_pressure,
        "pressure_modifier": pressure_modifier,
        "final_pressure": final_pressure,
        "evolution_mode": evolution_mode,
        "inputs": {
            "kernel_health": kernel_health,
            "risk": risk,
            "readiness": readiness,
            "elasticity": elasticity,
            "signals": signals,
        },
        "weights_before": {
            "stability": stability_w,
            "exploration": exploration_w,
            "convergence": convergence_w,
            "mutation_rate": mutation_rate,
            "gradient_boost": gradient_boost,
        },
        "weights_after": adjusted_matrix,
    }
