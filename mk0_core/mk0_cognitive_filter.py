# ============================================================
# CognitiveFilter — Fase E16
# Seleciona o modo cognitivo do ciclo baseado no insight.
# ============================================================

class CognitiveFilter:
    def __init__(self):
        pass

    # ------------------------------------------------------------
    # Selecionar modo cognitivo baseado no insight do ciclo
    # ------------------------------------------------------------
    def select_mode(self, insight):
        """
        Define o modo cognitivo de operação:
        - "conservative": score baixo → reduzir radicalidade
        - "balanced": score mediano → seguir fluxo padrão
        - "aggressive": score alto → incentivar expansão
        """
        score = insight["predicted_score"]

        if score < 0.10:
            return "conservative"
        elif score < 0.35:
            return "balanced"
        else:
            return "aggressive"

    # ------------------------------------------------------------
    # Aplicar o modo cognitivo ao conjunto de parâmetros
    # ------------------------------------------------------------
    def apply_mode(self, params, mode):
        """
        Ajuste fino baseado no modo cognitivo selecionado.
        """
        p = params.copy()

        if mode == "conservative":
            # reduzir risco
            p["momentum_min"] = max(p["momentum_min"], 0.45)
            p["atr_w"] = max(p["atr_w"] - 2, 1)

        elif mode == "aggressive":
            # explorar ranges mais amplos
            p["momentum_w"] *= 1.05
            p["atr_w"] *= 1.05

        # balanced → sem mudanças específicas
        return p
