from datetime import datetime
from typing import Optional, Dict, Any

from .mk0_lab_minivil.lab_manager import LabManager
from .e9_apply_engine import ApplyEngineE9  # <- integração do APPLY ENGINE


class AutoUpgradeEngine:
    """
    E8 — AUTO-UPGRADE ENGINE (Supervisor Evolutivo Oficial)
    Integrado com E9 — Apply Engine (modo seguro)

    Fluxo:
        1) recebe fraqueza do Mk0
        2) decide se deve iniciar Mini-VIL
        3) roda ciclo completo do laboratório
        4) valida se o upgrade é seguro
        5) chama o Apply Engine (modo seguro)
        6) registra decisão completa
    """

    def __init__(self, lab_manager: Optional[LabManager] = None):
        # Núcleo do Mini-Laboratório
        self.lab = lab_manager or LabManager()

        # Apply Engine (safe mode)
        self.apply_engine = ApplyEngineE9()

        # Histórico de decisões do Auto-Upgrade
        self.history = []

        # Políticas internas
        self._init_internal_policies()

    # ------------------------------------------------------------------
    # POLÍTICAS
    # ------------------------------------------------------------------
    def _init_internal_policies(self):
        self.min_score_threshold = 0.60
        self.require_at_least_n_minilabs = 1

    def _should_run_lab_for_weakness(self, weakness_data: Dict[str, Any]) -> bool:
        """
        Decide se vale a pena acionar o Mini-Lab.
        """
        component = weakness_data.get("component", "unknown")
        issue = weakness_data.get("issue", "")

        if not component.startswith("mk0_"):
            return False

        if issue in ("", "unspecified", "ignore"):
            return False

        return True

    def _is_approval_safe(self, approval: Dict[str, Any]) -> bool:
        """
        Valida se o upgrade proposto é seguro o suficiente para seguir.
        """
        if not approval:
            return False

        if approval.get("status") != "approved":
            return False

        score = approval.get("approved_score", 0)
        if score < self.min_score_threshold:
            return False

        return True

    # ------------------------------------------------------------------
    # FLUXO PRINCIPAL
    # ------------------------------------------------------------------
    def handle_weakness(self, weakness_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Entrada principal do Auto-Upgrade:
            fraqueza → Mini-Lab → aprovação → Apply Engine (safe)
        """
        timestamp = datetime.utcnow().isoformat()

        decision_record: Dict[str, Any] = {
            "timestamp": timestamp,
            "input_weakness": weakness_data,
            "lab_triggered": False,
            "lab_cycle": None,
            "upgrade_approved": False,
            "apply_result": None,
            "notes": []
        }

        # 1) Decidir se deve acionar Mini-VIL
        if not self._should_run_lab_for_weakness(weakness_data):
            decision_record["notes"].append(
                "Mini-Lab não acionado pelas políticas internas."
            )
            self.history.append(decision_record)
            return decision_record

        decision_record["lab_triggered"] = True

        # 2) Rodar laboratório
        cycle_result = self.lab.run_cycle(weakness_data)
        decision_record["lab_cycle"] = cycle_result

        approval = cycle_result.get("cycle", {}).get("approval", None)

        # 3) Validar segurança
        if not self._is_approval_safe(approval):
            decision_record["notes"].append(
                "Resultado do laboratório não passou nas políticas de segurança."
            )
            self.history.append(decision_record)
            return decision_record

        decision_record["upgrade_approved"] = True
        decision_record["notes"].append(
            "Upgrade aprovado pelo Auto-Upgrade Engine."
        )

        # 4) CHAMAR APPLY ENGINE (modo seguro)
        apply_result = self.apply_engine.apply_upgrade(approval)
        decision_record["apply_result"] = apply_result

        decision_record["notes"].append(
            "Apply Engine executado em modo seguro (nenhuma mutação real)."
        )

        # 5) Registrar e retornar
        self.history.append(decision_record)
        return decision_record


# ----------------------------------------------------------------------
# Runner simples de teste
# ----------------------------------------------------------------------
def main():
    engine = AutoUpgradeEngine()

    # Fraqueza de exemplo
    weakness_data = {
        "component": "mk0_operator",
        "issue": "param_oscillation",
        "details": {
            "ema_fast": "variando demais",
            "atr_mult": "instável"
        }
    }

    print("\n=== E8+E9 — AUTO-UPGRADE (SAFE MODE) ===\n")

    result = engine.handle_weakness(weakness_data)

    print(">>> Resultado final:")
    print(result)

    print("\nHistórico interno contém", len(engine.history), "registro(s).")
    print("\n⚠️ Nenhuma modificação real foi aplicada ao Mk0 (safe mode).")


if __name__ == "__main__":
    main()
