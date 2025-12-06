"""
MK0 Integrator v1
Módulo responsável por identificar automaticamente pontos de integração em projetos
e aplicar trechos de código quando necessário.

Agora inclui a função run_integration_plan(), usada pelo Scheduler v1.
"""

import os
import json
from datetime import datetime


def analyze_structure(root_dir: str) -> dict:
    """
    Varre a estrutura do projeto e identifica arquivos e padrões.
    Função simples para simulação.
    """
    files = []
    for base, _, fs in os.walk(root_dir):
        for f in fs:
            if f.endswith(".py"):
                files.append(os.path.join(base, f))

    return {
        "root": root_dir,
        "total_files": len(files),
        "files": files
    }


def choose_target_file(structure: dict, hints: list) -> str:
    """
    Seleciona automaticamente um arquivo com base em 'hints'.
    """
    for f in structure["files"]:
        score = 0
        low = f.lower()
        for h in hints:
            if h in low:
                score += 1
        if score >= len(hints):
            return f

    # fallback
    return structure["files"][0] if structure["files"] else None


def apply_integration(target_file: str, content: str) -> dict:
    """
    Apende conteúdo simples ao arquivo-alvo.
    """
    if not target_file:
        return {"ok": False, "reason": "Nenhum arquivo-alvo encontrado"}

    with open(target_file, "a", encoding="utf-8") as f:
        f.write("\n\n# === AUTO-INTEGRATED BLOCK ===\n")
        f.write(content)
        f.write("\n# === END AUTO-INTEGRATED BLOCK ===\n")

    return {"ok": True, "file": target_file}


def run_integration_plan(project_root: str, out_path: str, hints: list = None) -> dict:
    """
    Executa o plano de integração completo.
    Esta é a função que o Scheduler chama.
    """
    if hints is None:
        hints = ["risk", "simulator"]

    structure = analyze_structure(project_root)
    target = choose_target_file(structure, hints)

    integration_content = f"# Integração automática gerada em {datetime.now()}"

    result = apply_integration(target, integration_content)

    report = {
        "executed_at": str(datetime.now()),
        "project_root": project_root,
        "target_file": target,
        "integration_result": result
    }

    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=4)

    return report


# CLI – Execução manual
if __name__ == "__main__":
    rpt = run_integration_plan("mk0_core", "integration_report.json")
    print(json.dumps(rpt, indent=4))
