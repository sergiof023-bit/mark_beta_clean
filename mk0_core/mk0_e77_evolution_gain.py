from typing import Dict, Any


def compute_e77_evolution_gain(
    e70: Dict[str, Any],
    e73: Dict[str, Any],
    e75: Dict[str, Any],
    e76: Dict[str, Any]
) -> Dict[str, Any]:
    """
    E77 — Evolution Gain Controller

    Função responsável por ajustar o ganho evolutivo do ciclo com base em:

    - Saúde e coerência do kernel (E70)
    - Pressão evolutiva consolidada (E73)
    - Estabilidade integrada (E75)
    - Saturação e damping (E76)

    Este módulo controla:
        • cycle_gain (subida/descida)
        • gain_mode (boost / reduce / neutral)
        • escala final de mutação, gradiente e ganho
        • estabilidade final do kernel

    É um módulo crítico que impede "overshoot" evolutivo e evita divergência.
    """

    # =========================
    # • Extrair valores necessários
    # =========================
    health = e70.get("health", 0.85)
    coherence = e70.get("coherence", 0.80)
    risk = e70.get("risk", 0.20)
    readiness = e70.get("readiness", 0.80)

    final_pressure = e73.get("final_pressure", 0.40)

    consolidated_stability = e75.get("consolidated_stability", 0.60)
    stability_phase = e75.get("stability_phase", "transitional_stability")
    volatility_index = e75.get("volatility_index", 0.30)

    saturation_index = e76.get("saturation_index", 0.10)
    recommended_mut = e76.get("recommended_mutation_scale", 0.90)
    recommended_grad = e76.get("recommended_gradient_scale", 0.90)
    recommended_gain_scale = e76.get("recommended_cycle_gain_scale", 0.90)

    # =========================
    # • Definir modos de risco
    # =========================
    if risk > 0.70:
        risk_mode = "critical_risk"
    elif risk > 0.55:
        risk_mode = "high_risk"
    elif risk > 0.30:
        risk_mode = "medium_risk"
    else:
        risk_mode = "low_risk"

    # =========================
    # • Controlador de ganho
    # =========================

    # Base para o ganho do ciclo
    base_cycle_gain = (
        (health * 0.35) +
        (coherence * 0.25) +
        (readiness * 0.25) +
        ((1 - risk) * 0.15)
    )

    # Ajustar pelo damping/saturation do E76
    if saturation_index > 0.75:
        gain_modifier = 0.40
        gain_mode = "heavy_reduction"
    elif saturation_index > 0.40:
        gain_modifier = 0.60
        gain_mode = "moderate_reduction"
    elif saturation_index > 0.20:
        gain_modifier = 0.80
        gain_mode = "light_reduction"
    else:
        gain_modifier = 1.0
        gain_mode = "normal"

    # Ajustar pelo risco
    if risk_mode == "critical_risk":
        gain_modifier *= 0.40
        risk_flag = "risk_limiter_active"
    elif risk_mode == "high_risk":
        gain_modifier *= 0.70
        risk_flag = "risk_control_active"
    else:
        risk_flag = "risk_neutral"

    # Pressão interna — E73
    if final_pressure < 0.38:
        gain_modifier *= 1.10
        pressure_flag = "low_pressure_boost"
    elif final_pressure > 0.60:
        gain_modifier *= 0.85
        pressure_flag = "pressure_brake"
    else:
        pressure_flag = "pressure_balanced"

    # Estabilidade integrada — E75
    if consolidated_stability < 0.55:
        stability_flag = "instability_detected"
        gain_modifier *= 0.80
    else:
        stability_flag = "stable"

    # =========================
    # • Cálculo final do ganho evolutivo
    # =========================
    cycle_gain = base_cycle_gain * gain_modifier

    # Limites
    if cycle_gain > 1.20:
        cycle_gain = 1.20
    if cycle_gain < 0.20:
        cycle_gain = 0.20

    # =========================
    # • Escalas finais para mutação/gradiente
    # =========================
    final_mut_scale = recommended_mut * cycle_gain
    final_grad_scale = recommended_grad * cycle_gain
    final_cycle_gain_scale = recommended_gain_scale * cycle_gain

    return {
        "status": "ok",
        "cycle_gain": cycle_gain,
        "gain_mode": gain_mode,
        "risk_mode": risk_mode,
        "risk_flag": risk_flag,
        "pressure_flag": pressure_flag,
        "stability_flag": stability_flag,
        "final_mutation_scale": final_mut_scale,
        "final_gradient_scale": final_grad_scale,
        "final_cycle_gain_scale": final_cycle_gain_scale,
        "inputs": {
            "health": health,
            "coherence": coherence,
            "risk": risk,
            "readiness": readiness,
            "final_pressure": final_pressure,
            "consolidated_stability": consolidated_stability,
            "saturation_index": saturation_index,
            "recommended_mut": recommended_mut,
            "recommended_grad": recommended_grad,
            "recommended_gain_scale": recommended_gain_scale,
        }
    }
