import math
import random


class InsightEngine:
    """
    InsightEngine v2
    Fornece:
      - predict_raw(params)
      - predict_score(params)
      - analyze(params)  ← necessário para E16
      - select_mode(insight_dict)
    """

    def __init__(self):
        pass

    # ============================================================
    # E15 — Previsão antecipada simples
    # ============================================================
    def predict_raw(self, params):
        """
        Previsão simples baseada em uma função pseudo-matemática
        só para permitir o fluxo do operador.
        """
        return self._score_formula(params)

    # ============================================================
    # E17 — Previsão refinada
    # ============================================================
    def predict_score(self, params):
        """
        Previsão mais estável.
        """
        return self._score_formula(params)

    # ============================================================
    # E15/E16/E17 — Modelo interno para previsão
    # ============================================================
    def _score_formula(self, p):
        try:
            base = (
                (p["ema_fast"] % 500) / 500 * 0.3 +
                (p["ema_slow"] % 600) / 600 * 0.3 +
                (p["momentum_w"] % 30) / 30 * 0.15 +
                (p["atr_w"] % 80) / 80 * 0.15 +
                (p["atr_max_mult"] - p["atr_min_mult"]) * 0.1
            )
            return max(0.0, min(1.0, base))
        except Exception:
            return 0.5

    # ============================================================
    # E16 — Insight v2
    # ============================================================
    def analyze(self, params):
        """
        Gera o insight v2 usado no módulo cognitivo.
        """

        risk_index = float(params.get("momentum_min", 0.5))
        volatility_index = float(params.get("atr_w", 20)) / 20
        sensitivity_index = float(abs(params.get("ema_fast", 1) - params.get("ema_slow", 1))) / 500

        predicted_score = self.predict_score(params)

        return {
            "risk_index": risk_index,
            "volatility_index": volatility_index,
            "sensitivity_index": sensitivity_index,
            "predicted_score": predicted_score,
        }

    # ============================================================
    # E16 — Seleção do modo cognitivo
    # ============================================================
    def select_mode(self, insight):
        """
        Seleciona agressivo / equilibrado / conservador.
        """

        score = insight.get("predicted_score", 0.5)
        vol = insight.get("volatility_index", 1.0)
        risk = insight.get("risk_index", 0.5)

        if score > 0.65 and vol < 1.5:
            return "aggressive"
        if score < 0.35 or risk > 0.8:
            return "conservative"
        return "balanced"
