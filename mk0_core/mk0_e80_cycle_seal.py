from typing import Dict, Any


def compute_e80_cycle_seal(
    e70: Dict[str, Any],
    e73: Dict[str, Any],
    e74: Dict[str, Any],
    e75: Dict[str, Any],
    e76: Dict[str, Any],
    e77: Dict[str, Any],
    e78: Dict[str, Any],
    e79: Dict[str, Any],
) -> Dict[str, Any]:
    """
    E80 — Cycle Seal & Long-Run Readiness

    Este módulo é o "SELO FINAL" do ciclo evolutivo do Mk0.

    Objetivos:
      • Consolidar todas as métricas críticas (risco, estabilidade, convergência, pressão).
      • Decidir se o sistema está APTO para rodar em ciclos longos contínuos.
      • Definir parâmetros recomendados para:
            - intervalo de ciclo
            - número máximo de ciclos contínuos
            - modo de segurança
      • Gerar um "long_run_profile" que resume o estado final do ciclo.

    Ele NÃO mexe nos parâmetros do modelo em si — ele fecha o relatório de estado.
    """

    # ============================
    #   CAPTURA DOS VALORES-CHAVE
    # ============================
    # E70 — núcleo meta-evolutivo
    health = e70.get("health", 0.85)
    coherence = e70.get("coherence", 0.80)
    risk = e70.get("risk", 0.25)
    readiness = e70.get("readiness", 0.80)

    # E73 — pressão evolutiva consolidada
    final_pressure = e73.get("final_pressure", 0.45)
    pressure_mode = e73.get("evolution_mode", "balanced_mode")

    # E74 — convergência global
    global_convergence = e74.get("global_convergence", 0.65)
    drift_level = e74.get("drift_level", 0.30)
    global_supervision_signal = e74.get("global_supervision_signal", 0.0)

    # E75 — estabilidade consolidada
    consolidated_stability = e75.get("consolidated_stability", 0.60)
    volatility_index = e75.get("volatility_index", 0.30)

    # E76 — saturação / damping
    saturation_index = e76.get("saturation_index", 0.15)
    damping_factor = e76.get("damping_factor", 0.10)

    # E77 — ganho evolutivo
    cycle_gain = e77.get("cycle_gain", 0.80)
    final_cycle_gain_scale = e77.get("final_cycle_gain_scale", 0.85)

    # E78 — meta-convergência
    meta_conv_index = e78.get("meta_convergence_index", 0.70)
    safe_evolution_window = e78.get("safe_evolution_window", 0.60)

    # E79 — harmonia final
    harmonic_stability_index = e79.get("harmonic_stability_index", 0.65)
    harmonic_signal = e79.get("harmonic_signal", 0.60)
    safe_long_cycles = bool(e79.get("safe_long_cycles", False))
    cycle_damping_adjust = e79.get("cycle_damping_adjust", 0.85)

    # ============================
    #   ÍNDICES FINAIS
    # ============================

    # Índice de prontidão para ciclos longos
    long_run_readiness = (
        (health * 0.25)
        + (coherence * 0.20)
        + (consolidated_stability * 0.20)
        + (harmonic_stability_index * 0.20)
        + (safe_evolution_window * 0.15)
    )

    # Penalizações de risco / saturação / volatilidade
    penalty = (
        (risk * 0.30)
        + (saturation_index * 0.20)
        + (volatility_index * 0.20)
        + (max(drift_level, 0.0) * 0.20)
        - (max(global_supervision_signal, 0.0) * 0.10)
    )

    # Score final normalizado (0–1)
    long_run_score = long_run_readiness - penalty
    if long_run_score < 0.0:
        long_run_score = 0.0
    if long_run_score > 1.0:
        long_run_score = 1.0

    # ============================
    #   MODO DE EXECUÇÃO LONGA
    # ============================
    if long_run_score >= 0.70 and safe_long_cycles:
        long_run_mode = "allowed"
    elif long_run_score >= 0.45:
        long_run_mode = "restricted"
    else:
        long_run_mode = "blocked"

    # ============================
    #   RECOMENDAÇÃO DE INTERVALO
    # ============================
    # default: 5 segundos
    if long_run_mode == "allowed":
        # mais estável → intervalos mais agressivos (mais rápidos)
        if harmonic_stability_index > 0.80 and volatility_index < 0.25:
            recommended_cycle_interval_sec = 3
        elif harmonic_stability_index > 0.65:
            recommended_cycle_interval_sec = 5
        else:
            recommended_cycle_interval_sec = 8
    elif long_run_mode == "restricted":
        recommended_cycle_interval_sec = 10
    else:
        # modo bloqueado → operar apenas em ciclos lentos / teste
        recommended_cycle_interval_sec = 15

    # ============================
    #   RECOMENDAÇÃO DE NÚMERO DE CICLOS
    # ============================
    if long_run_mode == "allowed":
        # janela segura proporcional ao score
        recommended_max_cycles = int(200 * (0.5 + long_run_score / 2))
    elif long_run_mode == "restricted":
        recommended_max_cycles = int(100 * (0.3 + long_run_score / 2))
    else:
        recommended_max_cycles = 40  # modo bem conservador

    if recommended_max_cycles < 20:
        recommended_max_cycles = 20

    # ============================
    #   PERFIL FINAL DE EXECUÇÃO
    # ============================
    if long_run_mode == "allowed":
        safety_mode = "normal_guarded"
    elif long_run_mode == "restricted":
        safety_mode = "high_guard"
    else:
        safety_mode = "diagnostic_only"

    long_run_profile = {
        "mode": long_run_mode,
        "safety_mode": safety_mode,
        "score": long_run_score,
        "interval_seconds": recommended_cycle_interval_sec,
        "max_continuous_cycles": recommended_max_cycles,
        "harmonic_stability_index": harmonic_stability_index,
        "harmonic_signal": harmonic_signal,
        "cycle_damping_adjust": cycle_damping_adjust,
        "meta_convergence_index": meta_conv_index,
        "safe_evolution_window": safe_evolution_window,
        "pressure_mode": pressure_mode,
        "final_pressure": final_pressure,
    }

    # ============================
    #   FLAGS / RAZÕES
    # ============================
    flags = []

    if not safe_long_cycles:
        flags.append("harmonic_guard_active")

    if risk > 0.65:
        flags.append("high_risk")
    elif risk > 0.50:
        flags.append("elevated_risk")

    if saturation_index > 0.50:
        flags.append("high_saturation")
    elif saturation_index > 0.30:
        flags.append("moderate_saturation")

    if volatility_index > 0.40:
        flags.append("high_volatility")

    if long_run_mode == "blocked":
        flags.append("long_run_blocked")

    return {
        "status": "ok",
        "long_run_score": long_run_score,
        "long_run_mode": long_run_mode,
        "safety_mode": safety_mode,
        "recommended_cycle_interval_sec": recommended_cycle_interval_sec,
        "recommended_max_continuous_cycles": recommended_max_cycles,
        "long_run_profile": long_run_profile,
        "flags": flags,
        "inputs": {
            "health": health,
            "coherence": coherence,
            "risk": risk,
            "readiness": readiness,
            "final_pressure": final_pressure,
            "global_convergence": global_convergence,
            "drift_level": drift_level,
            "global_supervision_signal": global_supervision_signal,
            "consolidated_stability": consolidated_stability,
            "volatility_index": volatility_index,
            "saturation_index": saturation_index,
            "damping_factor": damping_factor,
            "cycle_gain": cycle_gain,
            "final_cycle_gain_scale": final_cycle_gain_scale,
            "meta_convergence_index": meta_conv_index,
            "safe_evolution_window": safe_evolution_window,
            "harmonic_stability_index": harmonic_stability_index,
            "harmonic_signal": harmonic_signal,
            "safe_long_cycles": safe_long_cycles,
            "cycle_damping_adjust": cycle_damping_adjust,
        },
    }
