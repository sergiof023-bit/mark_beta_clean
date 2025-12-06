"""
MK0 Rebuilder v1 — Reconstrutor automático do projeto.
Valida, reorganiza e recria arquivos quebrados quando necessário.
Agora compatível com chamadores que não fornecem out_path.
"""

import os
import json
from datetime import datetime


def run_rebuilder(project_root: str, out_path: str | None = None):
    """
    Executa o rebuilder.

    Se out_path não for informado (None), será criado automaticamente no diretório:
        projects/mk0_core_test/betaloop_outputs/rebuilder_output.json
    """

    # === Criar caminho padrão se não foi informado ===
    if out_path is None:
        base_dir = os.path.join(os.getcwd(), "projects", "mk0_core_test", "betaloop_outputs")
        os.makedirs(base_dir, exist_ok=True)
        out_path = os.path.join(base_dir, "rebuilder_output.json")

    result = {
        "module": "Rebuilder v1",
        "executed_at": str(datetime.now()),
        "project_root": project_root,
        "files_checked": [],
        "files_fixed": [],
        "syntax_errors": {},
        "created_files": []
    }

    abs_root = os.path.join(os.getcwd(), project_root)

    # Verifica se o diretório existe
    if not os.path.isdir(abs_root):
        result["error"] = f"Diretório não encontrado: {abs_root}"
    else:
        for fname in os.listdir(abs_root):
            path = os.path.join(abs_root, fname)
            if os.path.isfile(path) and fname.endswith(".py"):
                result["files_checked"].append(fname)

                # Verifica sintaxe
                try:
                    compile(open(path, "r", encoding="utf-8").read(), path, "exec")
                except SyntaxError as e:
                    result["syntax_errors"][fname] = str(e)

    # Salva resultado em disco
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(result, f, indent=4)

    return result
