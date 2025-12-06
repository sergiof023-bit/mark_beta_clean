#!/usr/bin/env python3
"""
MK0 Planner v1 — versão corrigida
Gerenciador de tarefas internas do Mark Zero Beta.
Agora suporta corretamente o parâmetro --module.
"""

import argparse
import json
import os
from datetime import datetime
import importlib

PLANNER_DB = "projects/mk0_core_test/planner_tasks.json"


def _load():
    if not os.path.exists(PLANNER_DB):
        return []
    try:
        with open(PLANNER_DB, "r") as f:
            return json.load(f)
    except:
        return []


def _save(tasks):
    os.makedirs(os.path.dirname(PLANNER_DB), exist_ok=True)
    with open(PLANNER_DB, "w") as f:
        json.dump(tasks, f, indent=4)


def add_task(description, module=None, depends_on=None):
    tasks = _load()
    task_id = max([t["id"] for t in tasks], default=0) + 1

    t = {
        "id": task_id,
        "description": description,
        "module": module,
        "depends_on": depends_on or [],
        "created_at": str(datetime.now()),
        "status": "pending"
    }

    tasks.append(t)
    _save(tasks)
    return t


def list_tasks():
    return _load()


def remove_task(task_id):
    tasks = _load()
    new_tasks = [t for t in tasks if t["id"] != task_id]
    _save(new_tasks)


def run_next_task():
    tasks = _load()
    pending = [t for t in tasks if t["status"] == "pending"]

    if not pending:
        print("[PLANNER] Nenhuma tarefa pendente.")
        return

    task = pending[0]

    print(f"[PLANNER] Executando tarefa ID={task['id']}: {task['description']}")

    # ===== NEW FIX: exec module =====
    if task["module"]:
        try:
            print(f"[PLANNER] Carregando módulo: {task['module']}")
            mod = importlib.import_module(task["module"])
            if hasattr(mod, "main"):
                mod.main()
                print("[PLANNER] Módulo executado com sucesso.")
            else:
                print("[PLANNER] Módulo não tem função main().")
        except Exception as e:
            print(f"[PLANNER] Erro executando módulo: {e}")
            return

    task["status"] = "completed"
    _save(tasks)
    print(f"[PLANNER] Tarefa ID={task['id']} concluída.")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--add", type=str, help="Adicionar nova tarefa")
    parser.add_argument("--module", type=str, help="Módulo Python associado")
    parser.add_argument("--list-tasks", action="store_true")
    parser.add_argument("--remove", type=int)
    parser.add_argument("--run-next", action="store_true")
    args = parser.parse_args()

    if args.add:
        t = add_task(args.add, args.module)
        print("Tarefa adicionada:")
        print(json.dumps(t, indent=4))
        return

    if args.list_tasks:
        print(json.dumps(list_tasks(), indent=4))
        return

    if args.remove:
        remove_task(args.remove)
        return

    if args.run_next:
        run_next_task()
        return


if __name__ == "__main__":
    main()
