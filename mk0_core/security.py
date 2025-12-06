"""
security.py — Módulo de segurança do Mark Zero.

Objetivo:
- limitar o que o MK0 pode fazer quando estiver gerando código
- evitar que scripts perigosos sejam aprovados automaticamente
- aplicar regras simples de sandbox e validação estrutural

Nesta versão é um esqueleto com validações leves.
"""

from __future__ import annotations
from pathlib import Path
from typing import Iterable


class Mk0Security:
    def __init__(self) -> None:
        # Palavras proibidas básicas (podem ser expandidas depois)
        self.blacklist_tokens: set[str] = {
            "os.system(",
            "subprocess.Popen",
            "subprocess.call",
            "rm -rf /",
        }

    def is_path_allowed(self, base_root: str | Path, target: str | Path) -> bool:
        """
        Garante que o MK0 só escreve dentro da árvore permitida.
        """
        base_root = Path(base_root).resolve()
        target = Path(target).resolve()
        try:
            target.relative_to(base_root)
            return True
        except ValueError:
            return False

    def scan_code_for_danger(self, code: str) -> list[str]:
        """
        Procura por tokens proibidos dentro de um trecho de código.
        """
        found: list[str] = []
        for token in self.blacklist_tokens:
            if token in code:
                found.append(token)
        return found

    def approve_code(self, code: str) -> bool:
        """
        Aprovação simples: só rejeita se encontrar tokens proibidos.
        """
        found = self.scan_code_for_danger(code)
        return not found

    def require_all(self, results: Iterable[bool]) -> bool:
        """
        Helper para checar múltiplas condições.
        """
        for r in results:
            if not r:
                return False
        return True
