# ================================================================
# META-HULUS — Núcleo Evolutivo Avançado (Versão Hardcore Estável)
# ================================================================

# 1) DNA Evolutivo — Parâmetros-alvo que guiam toda a convergência
DNA_EVOLUTIVO = {
    "convergencia_alvo": 0.78,
    "variancia_minima": 0.05,
    "variancia_maxima": 0.22,
    "oscilacao_maxima": 0.18,
}

# 2) BASELINE — Referência global para estabilidade computacional
BASELINE = {
    "score_base": 0.50,
    "drift_base": 0.10,
}

# 3) META-RULES — Regras globais de modulação evolutiva
META_RULES = {
    "limite_oscilacao": 0.20,
    "zona_confiavel": 0.72,
    "alerta_deriva": 0.25,
}

# ================================================================
# CLASSE PRINCIPAL — MetaHulus
# ================================================================

class MetaHulus:
    def __init__(self):
        self.dna = DNA_EVOLUTIVO
        self.rules = META_RULES
        self.base = BASELINE

    # núcleo que aplica ajustes no score e nos parâmetros
    def apply_rules(self, raw_score: float, params: dict) -> float:
        score = raw_score

        # penalidade por oscilação excessiva
        if raw_score > self.dna["convergencia_alvo"] + self.dna["variancia_maxima"]:
            score -= 0.05

        # reforço positivo
        if raw_score > self.rules["zona_confiavel"]:
            score += 0.02

        # alerta de deriva
        if abs(raw_score - self.base["score_base"]) > self.rules["alerta_deriva"]:
            score -= 0.03

        # saturação para segurança
        score = max(0.0, min(score, 1.0))
        return score

# ================================================================
# EXPORTS
# ================================================================

__all__ = [
    "DNA_EVOLUTIVO",
    "META_RULES",
    "BASELINE",
    "MetaHulus",
]
