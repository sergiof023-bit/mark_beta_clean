import math

class Mk0Predictor:
    """
    E15 — Evolution Score Predictor (ESP)
    Tenta prever a qualidade do ciclo ANTES de gerar o insight.
    Modelo simples e interpretável, baseado em:
    - ranges aprendidos
    - distância ao centro dos ranges
    - desvio dos melhores ciclos da memória
    """

    def __init__(self):
        print("[E15] Predictor carregado.")

    def predict_score(self, params, memory_ranges=None):
        """
        Retorna um score previsto entre -1.0 e +1.0
        baseado na distância dos ranges aprendidos.
        """

        score = 0
        count = 0

        for k, v in params.items():

            if memory_ranges and k in memory_ranges:
                center = memory_ranges[k]["avg"]
                dist = abs(v - center)

                # quanto mais perto do centro, maior o score
                norm = 1 / (1 + dist)
                score += norm
                count += 1

            else:
                # fallback simples: penalizar valores extremos
                score += 1 / (1 + abs(v))
                count += 1

        if count == 0:
            return 0

        # normaliza para -1 a +1
        final = (score / count) * 2 - 1

        return round(final, 4)
