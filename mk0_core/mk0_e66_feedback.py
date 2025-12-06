from typing import Dict, Any


def compute_e66_feedback(
    cycle: Dict[str, Any],
    minilabs: Dict[str, Any],
    comparison: Dict[str, Any]
) -> Dict[str, Any]:
    """
    E66 — Evolution Feedback Layer

    O bloco compara:
    - score do ciclo base (baseline)
    - score do melhor MiniLab
    - improvement (diferença entre baseline e best_lab)
    
    E gera correções evolutivas:
    - adjustment
    - effective_adjustment
    - new_stability
    - new_robustness
    """

    baseline = cycle["score"]
    best_score = minilabs["best_lab"]["experimental_score"]
    improvement = comparison["improvement"]

    # Ajuste base (pequeno, controlado)
    adjustment = 0.015

    # Ajuste efetivo proporcional à melhora
    effective_adjustment = adjustment * abs(improvement)

    new_stability = cycle["resilience"] + effective_adjustment
    new_robustness = cycle["resilience"] * (1 + effective_adjustment)

    return {
        "status": "ok",
        "baseline_score": baseline,
        "best_lab_score": best_score,
        "difference": improvement,
        "adjustment": adjustment,
        "effective_adjustment": effective_adjustment,
        "new_stability": new_stability,
        "new_robustness": new_robustness,
    }


__all__ = ["compute_e66_feedback"]
