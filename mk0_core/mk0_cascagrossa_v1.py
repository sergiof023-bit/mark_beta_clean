"""
MK0 CascaGrossa v1
Varredura estrutural simples do projeto e geração de relatório.
Agora padronizado para o Scheduler v1: run_cascagrossa(project_root, out_path)
"""

import os
import json
from datetime import datetime


def scan_project(root: str) -> dict:
    """
    Varrer estrutura do projeto, listar arquivos e diretórios.
    """
    file_list = []
    for base, _, files in os.walk(root):
        for f in files:
            if f.endswith(".py"):
                file_list.append(os.path.join(base, f))

    return {
        "root": root,
        "total_files": len(file_list),
        "files": file_list,
        "scanned_at": str(datetime.now())
    }


def run_cascagrossa(project_root: str, out_path: str) -> dict:
    """
    Função oficial chamada pelo Scheduler.
    Gera relatório estrutural e salva em out_path.
    """
    result = scan_project(project_root)

    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(result, f, indent=4)

    return result


# Execução manual
if __name__ == "__main__":
    rpt = run_cascagrossa("mk0_core", "cascagrossa_report.json")
    print(json.dumps(rpt, indent=4))
