from typing import Dict, Any


def compute_e62_mdl_stabilizer(e60: Dict[str, Any], e61: Dict[str, Any]) -> Dict[str, Any]:
    """
    E62 — MDL Stabilizer Layer

    Responsabilidade:
    - Construir camadas de estabilidade (short/mid/long)
    - Combinar RFI, sensibilidade e gradiente adaptativo
    - Produzir stability_score para as etapas seguintes
    """

    robustness = e60.get("robustness", 0.75)
    sensitivity = e60.get("sensitivity", 0.001)
    rfi = e60.get("RFI", 0.75)
    adaptive_gradient = e61.get("adaptive_gradient", 0.10)

    # Camadas de estabilização
    layers = {
        "short_term": {
            "damping": 0.87 + (adaptive_gradient * 0.005),
            "inertia": 0.15,
            "responsiveness": 0.40
        },
        "mid_term": {
            "damping": 0.91 + (adaptive_gradient * 0.003),
            "inertia": 0.43,
            "responsiveness": 0.40
        },
        "long_term": {
            "damping": 0.95 + (adaptive_gradient * 0.002),
            "inertia": 0.56 + (robustness * 0.02),
            "responsiveness": 0.27
        }
    }

    # Stability Score: combinação das três camadas + RFI
    stability_score = (
        (layers["short_term"]["damping"] * 0.32) +
        (layers["mid_term"]["damping"] * 0.32) +
        (layers["long_term"]["damping"] * 0.32) +
        (rfi * 0.04)
    )

    return {
        "status": "ok",
        "robustness": robustness,
        "sensitivity": sensitivity,
        "RFI": rfi,
        "adaptive_gradient": adaptive_gradient,
        "layers": layers,
        "stability_score": stability_score
    }


__all__ = ["compute_e62_mdl_stabilizer"]
