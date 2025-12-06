import os
import json
import shutil
from datetime import datetime
from typing import List, Dict, Any, Optional


class VersionControlE8:
    """
    E8 — VERSION CONTROL (Controle de Versões e Rollback)

    Responsável por:
      • criar snapshots (cópias seguras) de arquivos do Mk0 antes de upgrades
      • registrar metadados de cada upgrade
      • permitir rollback automático (restaurar versão anterior)
      • manter histórico organizado das versões evolutivas

    Estrutura padrão de diretórios:

      projects/
        mk0_versions/
          snapshots/
            2025-11-29_235900_000000/
              mk0_operator.py
              mk0_io.py
            2025-11-30_001500_123456/
              mk0_operator.py
          registry.json
    """

    def __init__(self):
        base_projects = "/home/sergio/Projetos/mark0_hippo/projects"
        self.base_path = os.path.join(base_projects, "mk0_versions")
        self.snapshots_dir = os.path.join(self.base_path, "snapshots")
        self.registry_path = os.path.join(self.base_path, "registry.json")

        os.makedirs(self.snapshots_dir, exist_ok=True)

        # Carrega o registro de snapshots
        self.registry: Dict[str, Dict[str, Any]] = self._load_registry()

    # ------------------------------------------------------------------
    # REGISTRY (registro JSON)
    # ------------------------------------------------------------------
    def _load_registry(self) -> Dict[str, Dict[str, Any]]:
        if not os.path.exists(self.registry_path):
            return {}

        try:
            with open(self.registry_path, "r") as f:
                data = json.load(f)
                if isinstance(data, dict):
                    return data
        except Exception:
            # Se der erro, retornamos um registro vazio
            return {}

        return {}

    def _save_registry(self) -> None:
        tmp_path = self.registry_path + ".tmp"
        with open(tmp_path, "w") as f:
            json.dump(self.registry, f, indent=4)
        os.replace(tmp_path, self.registry_path)

    # ------------------------------------------------------------------
    # SNAPSHOTS
    # ------------------------------------------------------------------
    def create_snapshot(
        self,
        files: List[str],
        label: Optional[str] = None,
        meta: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """
        Cria um snapshot de segurança dos arquivos informados.

        files: lista de caminhos absolutos de arquivos reais do Mk0.
        label: rótulo opcional para identificar o snapshot (ex: 'pre-upgrade-operator').
        meta:  metadados adicionais (ex: {'component': 'mk0_operator', 'issue': 'param_oscillation'}).
        """
        timestamp = datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%S.%f")
        snapshot_id = timestamp.replace(":", "").replace("-", "").replace(".", "_")

        snapshot_path = os.path.join(self.snapshots_dir, snapshot_id)
        os.makedirs(snapshot_path, exist_ok=True)

        copied_files = []

        for original_path in files:
            if not os.path.isfile(original_path):
                # Ignora arquivos inexistentes (não quebra fluxo)
                continue

            filename = os.path.basename(original_path)
            dest_path = os.path.join(snapshot_path, filename)
            shutil.copy2(original_path, dest_path)

            copied_files.append({
                "original": original_path,
                "snapshot": dest_path
            })

        record = {
            "snapshot_id": snapshot_id,
            "timestamp": timestamp,
            "label": label or "",
            "meta": meta or {},
            "files": copied_files
        }

        self.registry[snapshot_id] = record
        self._save_registry()

        return record

    def list_snapshots(self) -> List[Dict[str, Any]]:
        """
        Retorna a lista de snapshots registrados, ordenados por timestamp.
        """
        snapshots = list(self.registry.values())
        snapshots.sort(key=lambda r: r.get("timestamp", ""))
        return snapshots

    def get_snapshot(self, snapshot_id: str) -> Optional[Dict[str, Any]]:
        """
        Retorna os dados de um snapshot específico.
        """
        return self.registry.get(snapshot_id)

    # ------------------------------------------------------------------
    # ROLLBACK
    # ------------------------------------------------------------------
    def rollback(self, snapshot_id: str) -> Dict[str, Any]:
        """
        Restaura os arquivos de um snapshot para seus caminhos originais.

        Retorna um dicionário com o resultado da operação.
        """
        snapshot = self.get_snapshot(snapshot_id)
        if not snapshot:
            return {
                "snapshot_id": snapshot_id,
                "status": "error",
                "message": "Snapshot não encontrado."
            }

        restored = []
        failed = []

        for file_info in snapshot.get("files", []):
            original = file_info.get("original")
            backup = file_info.get("snapshot")

            if not (original and backup and os.path.isfile(backup)):
                failed.append({
                    "original": original,
                    "snapshot": backup,
                    "reason": "Arquivo de snapshot ausente ou inválido."
                })
                continue

            try:
                # Garante que o diretório de destino existe
                os.makedirs(os.path.dirname(original), exist_ok=True)
                shutil.copy2(backup, original)
                restored.append({
                    "original": original,
                    "snapshot": backup
                })
            except Exception as e:
                failed.append({
                    "original": original,
                    "snapshot": backup,
                    "reason": str(e)
                })

        result = {
            "snapshot_id": snapshot_id,
            "status": "ok" if not failed else "partial",
            "restored": restored,
            "failed": failed
        }

        return result


# ----------------------------------------------------------------------
# Runner simples de teste (não obrigatório para produção)
# ----------------------------------------------------------------------
def main():
    vc = VersionControlE8()

    print("\n=== E8 — VERSION CONTROL — MODO TESTE ===\n")

    operator_path = "/home/sergio/Projetos/mark0_hippo/mk0_core/mk0_operator.py"

    if not os.path.isfile(operator_path):
        print("⚠️ Arquivo mk0_operator.py não encontrado. Nenhum snapshot de teste foi criado.")
        print("Use este módulo a partir do Auto-Upgrade Engine ou em scripts específicos.\n")
        return

    print("Criando snapshot de teste do mk0_operator.py...\n")

    record = vc.create_snapshot(
        files=[operator_path],
        label="teste_manual",
        meta={"component": "mk0_operator", "reason": "manual_test"}
    )

    print("Snapshot criado:")
    print(json.dumps(record, indent=4, ensure_ascii=False))

    print("\nSnapshots registrados atualmente:", len(vc.list_snapshots()))
    print("⚠️ Nenhum rollback foi executado automaticamente neste modo de teste.\n")


if __name__ == "__main__":
    main()
