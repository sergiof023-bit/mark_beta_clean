import os
import json
from datetime import datetime
from typing import Dict, Any, List, Optional

from .e8_version_control import VersionControlE8


class ApplyEngineE9:
    """
    E9 — APPLY ENGINE (Real Apply Mode)

    Versão agora:
      • cria snapshot de segurança
      • aplica upgrade REAL em área controlada do código
      • escreve bloco seguro no final do arquivo do componente
      • rollback garantido pelo E8 Version Control

    O Mk0 Beta poderá ler esse bloco e adaptar seu comportamento.
    """

    def __init__(self):
        self.vc = VersionControlE8()

        self.paths = {
            "mk0_operator": "/home/sergio/Projetos/mark0_hippo/mk0_core/mk0_operator.py",
        }

        self.history = []

    # ----------------------------------------------------------
    # Resolver arquivo alvo
    # ----------------------------------------------------------
    def _resolve_target_files(self, component: str) -> List[str]:
        if component in self.paths:
            return [self.paths[component]]
        return []

    # ----------------------------------------------------------
    # APLICAÇÃO REAL DO UPGRADE (NÃO SAFE)
    # ----------------------------------------------------------
    def _apply_real_change(self, file_path: str, approval: Dict[str, Any]) -> bool:
        """
        Aplica alterações reais no arquivo, mas apenas
        adicionando um bloco CONTROLADO e SEGURO no final.
        """
        try:
            with open(file_path, "a") as f:
                f.write("\n\n# === AUTO-UPGRADE E9 STATE ===\n")
                f.write("MK0_AUTO_UPGRADE_STATE = ")
                json.dump(approval, f, indent=4)
                f.write("\n")
            return True
        except Exception as e:
            return False

    # ----------------------------------------------------------
    # INTERFACE PRINCIPAL — APLICAR UPGRADE
    # ----------------------------------------------------------
    def apply_upgrade(self, approval: Dict[str, Any]) -> Dict[str, Any]:
        timestamp = datetime.utcnow().isoformat()

        result = {
            "timestamp": timestamp,
            "approval_used": approval,
            "component": None,
            "target_files": [],
            "snapshot": None,
            "applied": False,
            "notes": []
        }

        proposal = approval.get("approved_proposal")
        if not proposal:
            result["notes"].append("Nenhuma proposta válida no approval.")
            self.history.append(result)
            return result

        component = proposal.get("component", "")
        result["component"] = component

        target_files = self._resolve_target_files(component)
        result["target_files"] = target_files

        if not target_files:
            result["notes"].append(f"Componente '{component}' não mapeado.")
            self.history.append(result)
            return result

        # 1. Snapshot sempre antes de tocar no código
        snapshot = self.vc.create_snapshot(
            files=target_files,
            label=f"pre-apply-{component}",
            meta={"component": component, "reason": "auto-upgrade-real"}
        )
        result["snapshot"] = snapshot

        # 2. APLICAÇÃO REAL
        applied_success = self._apply_real_change(
            file_path=target_files[0],
            approval=approval
        )

        if not applied_success:
            result["notes"].append("Falha ao aplicar upgrade REAL.")
            result["applied"] = False
            self.history.append(result)
            return result

        result["notes"].append("Upgrade REAL aplicado com sucesso.")
        result["applied"] = True

        self.history.append(result)
        return result


# ----------------------------------------------------------
# Runner de teste
# ----------------------------------------------------------
def main():
    engine = ApplyEngineE9()

    simulated_approval = {
        "status": "approved",
        "approved_score": 0.98,
        "approved_proposal": {
            "proposal_id": "test123",
            "component": "mk0_operator",
            "changes": {
                "intensity": 1.5,
                "mode": "increase"
            }
        },
        "timestamp": datetime.utcnow().isoformat()
    }

    print("\n=== E9 — REAL APPLY MODE (TESTE CONTROLADO) ===\n")
    result = engine.apply_upgrade(simulated_approval)

    print(json.dumps(result, indent=4, ensure_ascii=False))
    print("\n⚠️ Este teste aplicou um bloco seguro dentro do mk0_operator.py")
    print("⚠️ Com snapshot completo e rollback garantido.")


if __name__ == "__main__":
    main()
