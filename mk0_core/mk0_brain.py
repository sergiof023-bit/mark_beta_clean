import random
from mk0_core.metahulus import (
    DNA_EVOLUTIVO,
    META_RULES,
    BASELINE,
)


# ======================================================
# MK0 BRAIN — Núcleo Cognitivo Hardcore
# ======================================================

class Mk0Brain:
    def __init__(self):
        # baseline completo para avaliar proximidade dos parâmetros
        self.base = {
            "ema_fast": 50,
            "ema_slow": 200,
            "momentum_w": 10,
            "momentum_min": 1.0,
        }

        # ranges dinâmicos ajustáveis
        self.ranges = {
            "ema_fast_range": [5, 200],
            "ema_slow_range": [100, 400],
            "momentum_w_range": [5, 25],
            "momentum_min_range": [0.5, 2.0],
        }

        # metas evolutivas
        self.meta = DNA_EVOLUTIVO
        self.rules = META_RULES
        self.base_score = BASELINE["score_base"]

    # ======================================================
    # GERADOR DE PARÂMETROS
    # ======================================================
    def gerar_parametros(self):
        return {
            "ema_fast": random.uniform(*self.ranges["ema_fast_range"]),
            "ema_slow": random.uniform(*self.ranges["ema_slow_range"]),
            "momentum_w": random.uniform(*self.ranges["momentum_w_range"]),
            "momentum_min": random.uniform(*self.ranges["momentum_min_range"]),
        }

    # ======================================================
    # AVALIAÇÃO DOS PARÂMETROS (SCORE BRUTO)
    # ======================================================
    def avaliar_parametros(self, params):
        base = self.base

        # Afinidade dos parâmetros com o baseline
        afinidade = (
            0.4 * (1 - abs(params["ema_fast"] - base["ema_fast"]) / base["ema_fast"]) +
            0.3 * (1 - abs(params["ema_slow"] - base["ema_slow"]) / base["ema_slow"]) +
            0.2 * (1 - abs(params["momentum_w"] - base["momentum_w"]) / base["momentum_w"]) +
            0.1 * (1 - abs(params["momentum_min"] - base["momentum_min"]) / base["momentum_min"])
        )

        afinidade = max(0.0, min(afinidade, 1.0))

        # Combinação bruta antes do MetaHulus
        raw_score = 0.50 * afinidade + 0.50 * random.random()

        return raw_score

    # ======================================================
    # AJUSTE DE RANGES (APÓS META-HULUS)
    # ======================================================
    def ajustar_ranges(self, score, params):
        alvo = self.meta["convergencia_alvo"]

        # Aprimora ranges quando score → alvo
        fator = 1 + (score - alvo) * 0.05

        for chave in self.ranges:
            minimo, maximo = self.ranges[chave]
            centro = (minimo + maximo) / 2

            novo_min = centro - (centro - minimo) * fator
            novo_max = centro + (maximo - centro) * fator

            self.ranges[chave] = [max(1, novo_min), max(2, novo_max)]

        # Sanidade final
        for key in self.ranges:
            a, b = self.ranges[key]
            if a >= b:
                self.ranges[key] = [a, a + 1]

        return self.ranges
