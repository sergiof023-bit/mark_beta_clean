from typing import Dict, Any


def compute_e68_kernel_phase(e66: Dict[str, Any], e67: Dict[str, Any]) -> Dict[str, Any]:
    """
    E68 — Kernel Phase Determination

    Define qual é a fase evolutiva do kernel, com base em:
    - diferença entre baseline e MiniLab (E66)
    - elasticidade e modo do kernel (E67)
    - risco, prontidão e coerência que são herdados de etapas anteriores
    """

    difference = e66.get("difference", 0.0)
    elasticity = e67.get("elasticity_index", 0.8)
    kernel_mode = e67.get("kernel_mode", "adaptive_balance")

    # Fase padrão
    phase = "baseline_alignment"

    if difference < -0.05:
        phase = "precision_stabilization"
    elif difference > 0.05:
        phase = "expansion_alignment"
    else:
        phase = "neutral_calm"

    # Ajuste por elasticidade
    if elasticity > 0.82 and difference < 0:
        phase = "precision_stabilization"

    # Ajuste por modo do kernel
    if kernel_mode == "aggressive_growth" and difference < 0:
        phase = "precision_stabilization"

    # Risco e readiness virão do E65/E70 depois no pipeline,
    # mas o E68 já define campos básicos
    risk = e66.get("new_stability", 0.13)  # apenas pass-through simplificado
    readiness = 0.75 + (elasticity * 0.15)

    return {
        "status": "ok",
        "phase": phase,
        "elasticity": elasticity,
        "readiness": readiness,
        "risk": risk,
    }
