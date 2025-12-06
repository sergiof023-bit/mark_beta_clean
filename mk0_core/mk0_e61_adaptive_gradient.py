from typing import Dict, Any


def compute_e61_adaptive_gradient(e60: Dict[str, Any]) -> Dict[str, Any]:
    """
    E61 — Adaptive Gradient Layer

    Calcula um gradiente adaptativo baseado no RFI e sensibilidade do E60.
    Esse gradiente afeta as camadas seguintes (E62+).
    """

    robustness = e60.get("robustness", 0.75)
    sensitivity = e60.get("sensitivity", 0.001)
    rfi = e60.get("RFI", 0.75)

    # Cálculo: gradiente aumenta com robustez e cai com sensibilidade
    adaptive_gradient = (
        (robustness * 0.60) +
        (rfi * 0.35) -
        (sensitivity * 12)
    )

    # Limitadores mínimos e máximos
    adaptive_gradient = max(0.02, min(adaptive_gradient, 1.0))

    return {
        "status": "ok",
        "adaptive_gradient": adaptive_gradient,
        "robustness": robustness,
        "sensitivity": sensitivity,
        "RFI": rfi
    }


__all__ = ["compute_e61_adaptive_gradient"]
