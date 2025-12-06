import json
import os
from pathlib import Path
from typing import Dict, Any

from mk0_core.metahulus import DNA_EVOLUTIVO, META_RULES, BASELINE


"""
META-HULUS HARDCORE STABILIZER MODE
-----------------------------------

Objetivo deste módulo:

→ Pegar tudo o que já sabemos dos experimentos Hardcore (Pressure + Horizons)
  e consolidar em um perfil estável pronto para implantação no "cobaia".

Ele NÃO roda novos ciclos pesados.
Ele AGE COMO UM "DESTILADOR" dos resultados do laboratório, gerando:

  • um JSON de perfil estável em:
        projects/mk0_reports/metahulus_profiles/metahulus_safe_profile.json

  • um relatório textual amigável no console
"""


# Referências consolidadas dos experimentos de laboratório
LAB_REFERENCE = {
    "horizons": {
        "total_cycles": 100_000,
        "best_score": 0.849999,
        "best_cycle": 20_997,
        "branch_best": 3,
        "avg_per_branch": {
            "branch_1": 0.650025,
            "branch_2": 0.649579,
            "branch_3": 0.650287,
            "branch_4": 0.649911,
            "branch_5": 0.649865,
        },
    },
    "multibranch_long": {
        "total_cycles": 10_000,
        "avg_winners": 0.783_0,
        "std_winners": 0.0565,
        "best_score": 0.849_99,
        "picos_80_pct": 0.48,  # ~48% de picos >= 0.80
    },
    "pressure_mode": {
        "total_cycles": 100_000,
        "avg_score": 0.387_4,
        "std_score": 0.2053,
        "best_score": 0.947_884,
        "hard_fail_rate": 0.7129,   # ~71% < 0.50
        "high_hits_rate": 0.0137,   # ~1.37% >= 0.80
    },
}


def build_safe_profile() -> Dict[str, Any]:
    """
    Constrói um perfil "seguro" para implantação baseado nos dados do laboratório.

    Ideia:
      - Usamos como alvo operacional a faixa onde:
            • há muitos picos acima de 0.80
            • mas SEM a taxa absurda de falha dura do Hardcore Pressure Mode.

      - Consideramos:
            • alvo_score ≈ média vencedora dos multi-ramos longos (~0.78–0.79)
            • range aceitável de operação: 0.60 – 0.85
            • limite de falhas duras aceitável: máx. 20% < 0.50 em regime real
    """

    alvo_operacional = 0.783  # média vencedora dos testes longos
    score_min_operacional = 0.60
    score_max_operacional = 0.85

    # Parâmetros derivados de forma heurística a partir dos experimentos
    safe_meta_rules = dict(META_RULES)
    safe_dna = dict(DNA_EVOLUTIVO)

    # Ajustes de DNA evolutivo para modo "estável"
    safe_dna.update(
        {
            # Mantemos o teto de 0.85 como máximo saudável em regime real,
            # pois acima disso vimos o modo Hardcore explodir em falhas.
            "score_alvo": alvo_operacional,
            "score_min_operacional": score_min_operacional,
            "score_max_operacional": score_max_operacional,
            # Fator de agressividade reduzido em relação ao Hardcore puro
            "agressividade_base": 0.65,
            "agressividade_max": 0.85,
            # Janela sugerida de convergência
            "convergencia_janela": 500,
        }
    )

    # Ajustes de regras META focadas em implantação segura
    safe_meta_rules.update(
        {
            # Desligamos o modo de pressão extrema como padrão,
            # deixando apenas um "modo pressão moderada"
            "modo_pressao_default": "moderado",
            "limite_oscilacao": 0.20,   # oscilações acima disso ligam freio
            "zona_confiavel": 0.65,     # abaixo disso, liga monitoramento
            "alerta_deriva": 0.15,      # deriva acima disso aciona alarme
            "penalidade_falha_dura": 0.35,
            "bonus_alvo": 0.20,
        }
    )

    # Perfil operacional consolidado sugerido
    safe_operational_profile = {
        "nome_perfil": "MK0_META_SAFE_V1",
        "descricao": (
            "Perfil estável derivado de laboratório Hardcore + Horizons. "
            "Alvo de operação em torno de ~0.78 com contenção de falhas duras, "
            "mantendo picos saudáveis sem modo pressão extrema."
        ),
        "score": {
            "alvo": alvo_operacional,
            "min_operacional": score_min_operacional,
            "max_operacional": score_max_operacional,
        },
        "limites": {
            "falha_dura_max_aceitavel": 0.20,   # 20% em produção
            "high_hits_min_desejado": 0.10,     # 10% de ciclos >= 0.80
        },
    }

    profile = {
        "lab_reference": LAB_REFERENCE,
        "baseline": BASELINE,
        "dna_evolutivo_sugerido": safe_dna,
        "meta_rules_sugeridas": safe_meta_rules,
        "perfil_operacional": safe_operational_profile,
    }

    return profile


def save_profile(profile: Dict[str, Any]) -> Path:
    """
    Salva o perfil seguro em:
      projects/mk0_reports/metahulus_profiles/metahulus_safe_profile.json
    """
    base_dir = Path(__file__).resolve().parents[1]  # /home/sergio/Projetos/mark0_hippo
    out_dir = base_dir / "projects" / "mk0_reports" / "metahulus_profiles"
    out_dir.mkdir(parents=True, exist_ok=True)

    out_path = out_dir / "metahulus_safe_profile.json"
    with out_path.open("w", encoding="utf-8") as f:
        json.dump(profile, f, ensure_ascii=False, indent=4)

    return out_path


def print_summary(profile: Dict[str, Any], out_path: Path) -> None:
    lab = profile["lab_reference"]
    op = profile["perfil_operacional"]
    dna = profile["dna_evolutivo_sugerido"]
    meta = profile["meta_rules_sugeridas"]

    print("===== META-HULUS HARDCORE STABILIZER MODE =====")
    print()
    print("→ Perfil estável gerado a partir dos experimentos de laboratório.")
    print()
    print(">> Referências de laboratório:")
    print(
        f"   - Multi-ramos longos: média vencedores ≈ "
        f"{lab['multibranch_long']['avg_winners']:.6f}, "
        f"melhor score ≈ {lab['multibranch_long']['best_score']:.6f}"
    )
    print(
        f"   - Horizons 100k: melhor score = {lab['horizons']['best_score']:.6f}, "
        f"ciclo = {lab['horizons']['best_cycle']}"
    )
    print(
        f"   - Hardcore Pressure: média ≈ {lab['pressure_mode']['avg_score']:.6f}, "
        f"falhas duras ≈ {lab['pressure_mode']['hard_fail_rate']*100:.2f}%, "
        f"high-hits ≈ {lab['pressure_mode']['high_hits_rate']*100:.2f}%"
    )
    print()
    print(">> Perfil operacional sugerido (SAFE):")
    print(
        f"   - Nome do perfil: {op['nome_perfil']}"
    )
    print(
        f"   - Score alvo: {op['score']['alvo']:.6f} "
        f"(janela operacional: {op['score']['min_operacional']:.2f} – "
        f"{op['score']['max_operacional']:.2f})"
    )
    print(
        f"   - Falhas duras máx. aceitáveis em produção: "
        f"{op['limites']['falha_dura_max_aceitavel']*100:.1f}%"
    )
    print(
        f"   - High-hits mínimos desejados (>= 0.80): "
        f"{op['limites']['high_hits_min_desejado']*100:.1f}%"
    )
    print()
    print(">> Ajustes MetaHulus sugeridos:")
    print(
        f"   - modo_pressao_default: {meta['modo_pressao_default']}"
    )
    print(
        f"   - limite_oscilacao: {meta['limite_oscilacao']:.3f} | "
        f"zona_confiavel: {meta['zona_confiavel']:.3f} | "
        f"alerta_deriva: {meta['alerta_deriva']:.3f}"
    )
    print(
        f"   - agressividade_base: {dna['agressividade_base']:.3f} | "
        f"agressividade_max: {dna['agressividade_max']:.3f}"
    )
    print()
    print(">> Arquivo salvo em:")
    print(f"   {out_path}")
    print()
    print("===== META-HULUS HARDCORE STABILIZER CONCLUÍDO =====")


if __name__ == "__main__":
    profile = build_safe_profile()
    out_path = save_profile(profile)
    print_summary(profile, out_path)
