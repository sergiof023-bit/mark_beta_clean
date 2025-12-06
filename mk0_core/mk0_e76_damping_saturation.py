from typing import Dict, Any


def compute_e76_damping_saturation(
    e70: Dict[str, Any],
    e73: Dict[str, Any],
    e75: Dict[str, Any],
) -> Dict[str, Any]:
    """
    E76 — Evolution Damping & Saturation Layer

    Função:
    - Detectar saturação evolutiva (quando o sistema está “pressionado demais”)
    - Aplicar um fator de damping lógico que será usado pelos blocos seguintes
    - Sugerir escalas seguras para mutation/gradient/cycle_gain

    Entradas:
    - E70: estado meta-evolutivo (health, risk, improvement, etc.)
    - E73: matriz de pressão evolutiva (final_pressure, evolution_mode)
    - E75: estabilidade consolidada e volatilidade (stability_phase, volatility_index)
    """

    # --- Leituras de E70 (estado global) ---
    health = float(e70.get("health", 0.85))
    coherence = float(e70.get("coherence", 0.80))
    risk = float(e70.get("risk", 0.20))
    readiness = float(e70.get("readiness", 0.75))
    improvement = float(e70.get("improvement", 0.0))

    # --- Leituras de E73 (pressão) ---
    final_pressure = float(e73.get("final_pressure", 0.70))
    pressure_mode = e73.get("evolution_mode", "balanced_mode")

    # --- Leituras de E75 (estabilidade/volatilidade) ---
    consolidated_stability = float(e75.get("consolidated_stability", 0.55))
    volatility_index = float(e75.get("volatility_index", 0.30))
    stability_phase = e75.get("stability_phase", "transitional_stability")
    recommended_cycle_tempo = e75.get("recommended_cycle_tempo", "normal")

    # ------------------------------------------------------------------
    # Cálculo de SATURATION INDEX
    # ------------------------------------------------------------------
    # Saturação aumenta com:
    # - pressão final alta
    # - volatilidade alta
    # - risco alto
    # - estabilidade alta + melhoria positiva (risco de overfitting interno)

    pressure_term = max(0.0, final_pressure - 0.45) * 0.8  # só conta forte acima de ~0.45
    volatility_term = volatility_index
    risk_term = max(0.0, risk - 0.45) * 0.9
    overfit_term = max(0.0, consolidated_stability - 0.65) * max(0.0, improvement) * 1.2

    saturation_raw = (
        pressure_term * 0.35 +
        volatility_term * 0.25 +
        risk_term * 0.25 +
        overfit_term * 0.15
    )

    saturation_index = max(0.0, min(1.0, saturation_raw))

    # ------------------------------------------------------------------
    # Damping Factor
    # ------------------------------------------------------------------
    # damping_factor ∈ [0, 0.5]
    # 0.0  → sem damping adicional
    # 0.15 → damping leve
    # 0.30 → damping moderado
    # 0.45 → damping forte

    if saturation_index < 0.25:
        base_damping = 0.05
        damping_mode = "minimal_damping"
    elif saturation_index < 0.50:
        base_damping = 0.18
        damping_mode = "soft_damping"
    elif saturation_index < 0.75:
        base_damping = 0.30
        damping_mode = "moderate_damping"
    else:
        base_damping = 0.45
        damping_mode = "strong_damping"

    # Ajuste fino pelo stability_phase
    phase_bonus = 0.0
    if stability_phase == "fragile_stability":
        phase_bonus += 0.08
    elif stability_phase == "transitional_stability":
        phase_bonus += 0.04
    # se estiver em deep_consolidation, podemos aliviar um pouco
    elif stability_phase == "deep_consolidation":
        phase_bonus -= 0.04

    damping_factor = max(0.0, min(0.5, base_damping + phase_bonus))

    # ------------------------------------------------------------------
    # Escalas recomendadas para blocos seguintes
    # ------------------------------------------------------------------
    # Escala aplicada sobre mutation/gradient/cycle_gain:
    # 1.0 → sem alteração
    # <1.0 → reduz intensidade
    # Nunca aumenta aqui — E76 é uma camada de freio

    recommended_mutation_scale = max(0.4, 1.0 - damping_factor * 1.2)
    recommended_gradient_scale = max(0.5, 1.0 - damping_factor)
    # cycle_gain mais agressivo ainda no corte
    recommended_cycle_gain_scale = max(0.35, 1.0 - damping_factor * 1.4)

    flags = []

    if saturation_index > 0.60:
        flags.append("high_saturation")
    if volatility_index > 0.45:
        flags.append("high_volatility")
    if risk > 0.65:
        flags.append("high_risk")
    if damping_mode in ("moderate_damping", "strong_damping"):
        flags.append("damping_active")

    return {
        "status": "ok",
        "saturation_index": saturation_index,
        "damping_factor": damping_factor,
        "damping_mode": damping_mode,
        "pressure_mode": pressure_mode,
        "final_pressure": final_pressure,
        "consolidated_stability": consolidated_stability,
        "volatility_index": volatility_index,
        "stability_phase": stability_phase,
        "recommended_cycle_tempo": recommended_cycle_tempo,
        "recommended_mutation_scale": recommended_mutation_scale,
        "recommended_gradient_scale": recommended_gradient_scale,
        "recommended_cycle_gain_scale": recommended_cycle_gain_scale,
        "flags": flags,
        "inputs": {
            "health": health,
            "coherence": coherence,
            "risk": risk,
            "readiness": readiness,
            "improvement": improvement,
        },
    }
