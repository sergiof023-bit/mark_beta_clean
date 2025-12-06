from typing import Dict, Any


def compute_e74_convergence_supervisor(
    e70: Dict[str, Any],
    e71: Dict[str, Any],
    e72: Dict[str, Any],
    e73: Dict[str, Any],
) -> Dict[str, Any]:
    """
    E74 — Evolutionary Convergence Supervisor

    Supervisiona a coerência global da evolução usando:
    - Estado meta (E70)
    - Horizonte/contexto (E71)
    - Governança de segurança (E72)
    - Matriz de pressão evolutiva (E73)

    Saída:
    - convergência global
    - nível de drift
    - modo de supervisão
    - sinais de suavização / reforço
    """

    # Extract core metrics
    health = float(e70.get("health", 0.85))
    coherence = float(e70.get("coherence", 0.80))
    risk = float(e70.get("risk", 0.20))
    readiness = float(e70.get("readiness", 0.75))

    improvement = float(e70.get("improvement", 0.0))
    evolution_mode = e70.get("evolution_mode", "adaptive_evolution")

    horizon = e71.get("horizon", {})
    structural_tension = float(horizon.get("structural_tension", 0.0))

    meta_profile = e71.get("meta_profile", {})
    risk_band = meta_profile.get("risk_band", "moderate")
    tempo = meta_profile.get("tempo", "balanced")
    evolution_style = meta_profile.get("evolution_style", "unknown_style")

    safety_mode = e72.get("safety_mode", "neutral")
    pressure = float(e73.get("final_pressure", 0.7))
    pressure_mode = e73.get("evolution_mode", "balanced_mode")

    # ------------------------------------------------------------------
    # Cálculo da convergência global
    # ------------------------------------------------------------------
    # Convergência cresce com:
    # - alta coherência
    # - boa saúde
    # - melhoria positiva
    # - readiness alto
    # - tensão estrutural moderada (nem 0, nem explodindo)

    base_conv = (
        (coherence * 0.35) +
        (health * 0.25) +
        (max(0.0, improvement) * 0.20) +
        (readiness * 0.15) +
        (max(0.0, 0.25 - abs(structural_tension - 0.12)) * 0.05)
    )

    # Normalização leve
    global_convergence = max(0.0, min(1.0, base_conv))

    # ------------------------------------------------------------------
    # Drift (tendência a sair da rota)
    # ------------------------------------------------------------------
    # Drift maior quando:
    # - risco alto
    # - pressão alta demais
    # - tensão estrutural muito alta
    # - coerência baixa

    drift_raw = (
        (risk * 0.40) +
        (max(0.0, pressure - 0.80) * 0.25) +
        (max(0.0, structural_tension - 0.15) * 1.10) +
        ((1.0 - coherence) * 0.25)
    )
    drift_level = max(0.0, min(1.0, drift_raw))

    # ------------------------------------------------------------------
    # Definir modo de supervisão
    # ------------------------------------------------------------------
    if drift_level < 0.20 and global_convergence > 0.70:
        supervisor_mode = "tight_convergence"
    elif drift_level < 0.40:
        supervisor_mode = "normal_convergence"
    elif drift_level < 0.70:
        supervisor_mode = "drift_control"
    else:
        supervisor_mode = "critical_drift_control"

    # ------------------------------------------------------------------
    # Sinais de suavização / reforço
    # ------------------------------------------------------------------
    need_smoothing = drift_level > 0.35 or safety_mode == "brake"
    allow_stronger_updates = (drift_level < 0.25) and (risk_band in ["low", "moderate"])

    smoothing_factor = 0.0
    convergence_boost = 0.0

    if need_smoothing:
        # mais drift → mais suavização
        smoothing_factor = min(0.35, 0.15 + drift_level * 0.35)
    if allow_stronger_updates and global_convergence > 0.55:
        convergence_boost = min(0.25, (global_convergence - 0.55) * 0.5)

    # Sinal composto global:
    # - 0 → neutro
    # - negativo → suavizar / desacelerar
    # - positivo → reforçar convergência
    global_supervision_signal = convergence_boost - smoothing_factor

    return {
        "status": "ok",
        "global_convergence": global_convergence,
        "drift_level": drift_level,
        "supervisor_mode": supervisor_mode,
        "risk_band": risk_band,
        "tempo": tempo,
        "evolution_style": evolution_style,
        "safety_mode": safety_mode,
        "pressure_mode": pressure_mode,
        "pressure": pressure,
        "structural_tension": structural_tension,
        "improvement": improvement,
        "smoothing_factor": smoothing_factor,
        "convergence_boost": convergence_boost,
        "global_supervision_signal": global_supervision_signal,
        "inputs": {
            "health": health,
            "coherence": coherence,
            "risk": risk,
            "readiness": readiness,
            "evolution_mode": evolution_mode,
        },
    }
