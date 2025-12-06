class CognitiveStabilizer:
    """
    E17 — Estabilizador Cognitivo
    Seleciona entre Path A e Path B usando o InsightEngine real.
    """

    def __init__(self):
        print("[E17] CognitiveStabilizer carregado.")

    def stabilize(self, params, insight_engine):
        """
        Recebe os params blend e o OBJETO InsightEngine.
        Gera dois caminhos e escolhe o melhor.
        """

        # ==== PATH A (padrão) ====
        path_a = dict(params)

        # ==== PATH B (leve suavização) ====
        path_b = {}
        for k, v in params.items():
            path_b[k] = v * 0.97 + 0.03 * (v / 1.05)

        # ==== Avaliação via InsightEngine (OBJETO) ====
        score_a = insight_engine.predict_score(path_a)
        score_b = insight_engine.predict_score(path_b)

        print("[E17] === Selecionando Caminho Vencedor ===")
        print(f"[E17] Score A = {score_a:.4f}")
        print(f"[E17] Score B = {score_b:.4f}")

        if score_b > score_a:
            print("[E17] Caminho B selecionado (mais estável).")
            return path_b

        print("[E17] Caminho A selecionado (padrão mantido).")
        return path_a
