from typing import Dict, Any


def compute_e65_eck_layer(
    e60: Dict[str, Any],
    e61: Dict[str, Any],
    e62: Dict[str, Any],
    e63: Dict[str, Any],
    e64: Dict[str, Any]
) -> Dict[str, Any]:
    """
    E65 — ECK Layer (Evolution Coherence Kernel)

    Funções:
    - Consolidar coerência evolutiva
    - Gerar métricas de risco/adaptação
    - Gerar o "evolution readiness" usado por E66+
    """

    robustness = e60.get("robustness", 0.75)
    sensitivity = e60.get("sensitivity", 0.001)
    stability_score = e62.get("stability_score", 0.65)
    adaptive_gradient = e61.get("adaptive_gradient", 0.10)
    structural_tension = e63.get("structural_tension", 0.10)

    # Coerência entre camadas
    coherence_index = (
        (robustness * 0.40) +
        (stability_score * 0.40) +
        (adaptive_gradient * 0.20)
    )

    # Risco evolutivo
    risk_level = max(0.02, min(1.0, sensitivity * 12))

    # Readiness evolutivo
    evolution_readiness = max(
        0.05,
        min(1.0, (coherence_index * 0.75) + (0.25 * (1 - risk_level)))
    )

    # Kernel mode
    if evolution_readiness > 0.82:
        kernel_mode = "aggressive_growth"
    elif evolution_readiness > 0.60:
        kernel_mode = "balanced_growth"
    else:
        kernel_mode = "protective_mode"

    # Pacote final
    return {
        "status": "ok",
        "robustness": robustness,
        "sensitivity": sensitivity,
        "stability_score": stability_score,
        "adaptive_gradient": adaptive_gradient,
        "structural_tension": structural_tension,
        "coherence_index": coherence_index,
        "risk_level": risk_level,
        "evolution_readiness": evolution_readiness,
        "kernel_mode": kernel_mode
    }


__all__ = ["compute_e65_eck_layer"]
