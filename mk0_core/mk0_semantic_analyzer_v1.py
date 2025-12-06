"""
MK0 Semantic Analyzer v1
Agora compatível com o Scheduler v1:
run_semantic_analyzer(project_root, out_path)
"""

import os
import ast
import json
from datetime import datetime


def analyze_file(path: str) -> dict:
    """
    Analisa um único arquivo Python e retorna:
    - número de funções
    - número de classes
    - imports detectados
    """
    try:
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
        tree = ast.parse(content)
    except Exception as e:
        return {"file": path, "error": str(e)}

    funcs = [n.name for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)]
    classes = [n.name for n in ast.walk(tree) if isinstance(n, ast.ClassDef)]

    imports = []
    for n in ast.walk(tree):
        if isinstance(n, ast.Import):
            for alias in n.names:
                imports.append(alias.name)
        elif isinstance(n, ast.ImportFrom):
            module = n.module if n.module else ""
            for alias in n.names:
                imports.append(f"{module}.{alias.name}")

    return {
        "file": path,
        "functions": funcs,
        "classes": classes,
        "imports": imports,
    }


def scan_project_semantics(root: str) -> dict:
    """
    Varre TODO o projeto e gera análise semântica básica.
    """
    report = {
        "project_root": root,
        "files": [],
        "generated_at": str(datetime.now())
    }

    for base, _, files in os.walk(root):
        for f in files:
            if f.endswith(".py"):
                full_path = os.path.join(base, f)
                report["files"].append(analyze_file(full_path))

    return report


def run_semantic_analyzer(project_root: str, out_path: str) -> dict:
    """
    Função oficial usada pelo Scheduler.
    """
    result = scan_project_semantics(project_root)

    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(result, f, indent=4)

    return result


# Execução manual
if __name__ == "__main__":
    rpt = run_semantic_analyzer("mk0_core", "semantic_report.json")
    print(json.dumps(rpt, indent=4))
