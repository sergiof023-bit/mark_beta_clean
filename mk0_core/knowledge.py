"""
Módulo de conhecimento do MK0.
Responsável por armazenar padrões, referências e modelos.
"""

class Mk0KnowledgeBase:
    def __init__(self):
        self.storage = {}

    def get(self, key, default=None):
        return self.storage.get(key, default)

    def set(self, key, value):
        self.storage[key] = value

    def list_keys(self):
        return list(self.storage.keys())

    def debug(self):
        return {
            "total_items": len(self.storage),
            "keys": list(self.storage.keys())
        }
