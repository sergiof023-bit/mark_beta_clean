import random
from typing import Dict, Any, List


def _generate_single_minilab(seed: int, cycle_base: Dict[str, Any]) -> Dict[str, Any]:
    """
    Gera um MiniLab sintético totalmente compatível com o Evolution Engine.
    """
    random.seed(seed)

    robustness_var = random.uniform(0.70, 0.78)
    stability_var = random.uniform(0.63, 0.70)
    sensitivity_var = random.uniform(0.0002, 0.02)

    experimental_score = (
        robustness_var * 0.33 +
        stability_var * 0.33 +
        (1 - sensitivity_var) * 0.34
    )

    return {
        "id": seed,
        "seed": seed,
        "robustness_var": robustness_var,
        "stability_var": stability_var,
        "sensitivity_var": sensitivity_var,
        "experimental_score": experimental_score,
        "preferred_horizon": "long"
    }


def run_minilabs(cycle_base: Dict[str, Any], num_labs: int = 5) -> Dict[str, Any]:
    """
    Executa múltiplos MiniLabs paralelos e retorna estatísticas compatíveis.
    """

    labs: List[Dict[str, Any]] = []

    for _ in range(num_labs):
        seed = random.randint(1, 999999)
        lab = _generate_single_minilab(seed, cycle_base)
        labs.append(lab)

    best_lab = max(labs, key=lambda x: x["experimental_score"])

    return {
        "status": "ok",
        "count": num_labs,
        "best_lab": best_lab,
        "all_labs": labs
    }


__all__ = ["run_minilabs"]
