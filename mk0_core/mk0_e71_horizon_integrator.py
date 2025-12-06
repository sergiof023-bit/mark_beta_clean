from typing import Dict, Any


def compute_e71_horizon_integrator(e70: Dict[str, Any]) -> Dict[str, Any]:
    """
    E71 — Horizon Integrator
    Integra:
    - Fase do kernel
    - Modo evolutivo
    - Coerência + elasticidade
    - Tensões estruturais do sistema
    E gera:
    - Vetores de foco
    - Peso de horizonte
    - Sinais evolutivos
    """

    phase = e70.get("kernel_phase", "neutral")
    mode = e70.get("kernel_mode", "adaptive")
    health = e70.get("health", 0.80)
    coherence = e70.get("coherence", 0.75)
    risk = e70.get("risk", 0.20)
    readiness = e70.get("readiness", 0.75)
    elasticity = e70.get("elasticity", 0.75)

    # Peso dos três horizontes (curto/médio/longo)
    short_w = max(0.1, min(0.45, (1 - elasticity) * 0.40))
    long_w = max(0.25, min(0.60, elasticity * 0.55))
    mid_w = 1 - (short_w + long_w)

    horizon_weights = {
        "short": short_w,
        "mid": mid_w,
        "long": long_w
    }

    # Seleção do horizonte dominante
    if long_w >= max(short_w, mid_w):
        preferred = "long"
    elif mid_w >= max(short_w, long_w):
        preferred = "mid"
    else:
        preferred = "short"

    # Tensão estrutural
    structural_tension = max(0.02, min(1.0, abs(health - coherence) * 0.25))

    # Vetor de foco (modo evolutivo)
    stability_focus = 0.45 + (health * 0.05)
    exploration_focus = 0.10 + (elasticity * 0.02)
    convergence_focus = 0.45 + (coherence * 0.03)

    # Perfil meta-evolutivo
    if risk > 0.65:
        risk_band = "critical"
    elif risk > 0.40:
        risk_band = "high"
    elif risk > 0.20:
        risk_band = "moderate"
    else:
        risk_band = "low"

    meta_profile = {
        "risk_band": risk_band,
        "tempo": "fast_adaptive" if readiness > 0.82 else "normal",
        "evolution_style": f"{preferred}_stability_fast_adaptive"
    }

    # Sinais evolutivos
    signals = {
        "should_slow_down": risk_band in ["high", "critical"],
        "can_push_exploration": readiness > 0.80 and risk < 0.35,
        "is_long_term_mode": preferred == "long",
        "is_short_term_mode": preferred == "short"
    }

    return {
        "status": "ok",
        "horizon": {
            "weights": horizon_weights,
            "preferred": preferred,
            "structural_tension": structural_tension
        },
        "focus_vector": {
            "stability_focus": stability_focus,
            "exploration_focus": exploration_focus,
            "convergence_focus": convergence_focus
        },
        "kernel_snapshot": {
            "phase": phase,
            "mode": mode,
            "health": health,
            "coherence": coherence,
            "risk": risk,
            "readiness": readiness,
            "elasticity": elasticity
        },
        "meta_profile": meta_profile,
        "signals": signals
    }


__all__ = ["compute_e71_horizon_integrator"]
