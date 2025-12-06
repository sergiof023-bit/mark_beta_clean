from typing import Dict, Any


def compute_e60_meta_analysis(
    cycle: Dict[str, Any],
    minilabs: Dict[str, Any],
    comparison: Dict[str, Any]
) -> Dict[str, Any]:
    """
    E60 — Meta-Analysis Core Layer

    Analisa:
    - ciclo base,
    - melhores MiniLabs,
    - diferença entre baseline e experimental,
    para construir as métricas fundamentais: robustez, sensibilidade, RFI.
    """

    best = minilabs["best_lab"]

    robustness = (cycle["resilience"] * 0.45) + (best["robustness_var"] * 0.55)
    sensitivity = best.get("sensitivity_var", 0.005)

    # Robustness–Flexibility Index
    RFI = (
        (robustness * 0.70)
        + ((1 - sensitivity) * 0.30)
    )

    return {
        "status": "ok",
        "history_len": len(minilabs["all_labs"]),
        "robustness": robustness,
        "sensitivity": sensitivity,
        "RFI": RFI,
        "cycle_score": cycle["score"],
        "best_lab_score": best["experimental_score"],
        "improvement": comparison["improvement"],
    }


__all__ = ["compute_e60_meta_analysis"]
