# ===== META-HULUS PROFILE LOADER (Versão Nuvem v2) =====
# Compatível com perfis completos gerados pelo laboratório.
# Extrai automaticamente o bloco "perfil_operacional".

import os
import json


class MetaHulusProfileLoader:

    def __init__(self):
        # Caminho correto na nuvem
        self.profile_dir = "/root/mark0/mark0_beta_clean/projects/mk0_reports/metahulus_profiles"

        if not os.path.exists(self.profile_dir):
            print(f"[MetaHulusProfileLoader] ❌ Diretório não encontrado: {self.profile_dir}")
            self.valid_profiles = []
            return

        self.valid_profiles = [
            f for f in os.listdir(self.profile_dir)
            if f.endswith(".json")
        ]

    # -----------------------------------------------------
    def load_profile(self):
        """
        Carrega um perfil Meta-Hulus completo e extrai o bloco 'perfil_operacional'.
        """
        if not self.valid_profiles:
            print("[MetaHulusProfileLoader] ❌ Nenhum perfil válido encontrado.")
            return None

        # Pegamos o primeiro perfil (no futuro: suporte para múltiplos/seleção)
        filename = self.valid_profiles[0]
        full_path = os.path.join(self.profile_dir, filename)

        print(f"[MetaHulusProfileLoader] ✔ Carregando perfil:", filename)

        try:
            with open(full_path, "r") as f:
                data = json.load(f)
        except Exception as e:
            print("[MetaHulusProfileLoader] ❌ Erro ao ler o JSON:", e)
            return None

        # Extrai o bloco correto
        if "perfil_operacional" not in data:
            print("[MetaHulusProfileLoader] ❌ JSON carregado, mas sem 'perfil_operacional'.")
            return None

        profile = data["perfil_operacional"]

        # Proteção extra: garantir que os campos essenciais existam
        if "score" not in profile or "limites" not in profile:
            print("[MetaHulusProfileLoader] ❌ Perfil operacional inválido — campos ausentes.")
            return None

        print(f"[MetaHulusProfileLoader] ✔ Perfil carregado: {profile.get('nome_perfil', 'N/A')}")
        return profile
