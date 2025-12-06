# ============================================================
# MK0 — IO LAYER (Camada de Entrada/Saída)
# ============================================================

class Mk0IO:
    """
    Camada de I/O do MK0.
    Simples, mas com métodos padronizados:
      - info
      - warn
      - error
      - success
      - print_header
    """

    def __init__(self):
        pass

    # --------------------------------------------------------
    # Métodos de saída formatada
    # --------------------------------------------------------

    def info(self, msg: str):
        print(f"[INFO] {msg}")

    def warn(self, msg: str):
        print(f"[WARN] {msg}")

    def error(self, msg: str):
        print(f"[ERROR] {msg}")

    def success(self, msg: str):
        print(f"[SUCCESS] {msg}")

    def print_header(self, title: str):
        print("\n===========================================")
        print(f"   {title}")
        print("===========================================")
