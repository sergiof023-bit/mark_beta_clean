# ================================================
# Mk0 — AutoDiscovery Oficial de MiniLabs
# Lê arquivos de configuração em /config
# ================================================

import os
import json

BASE_PATH = "/root/mark0/mark0_beta_clean/config"
PORTS_MAP_FILE = f"{BASE_PATH}/minilab_ports_map.txt"
NODES_FILE = f"{BASE_PATH}/mk0_nodes.json"


def load_ports_map():
    """
    Lê minilab_ports_map.txt
    Formato:
        minilab_01 9001
        minilab_02 9002
    """
    ports = {}

    if not os.path.exists(PORTS_MAP_FILE):
        print("[DISCOVERY] Arquivo minilab_ports_map.txt não encontrado.")
        return ports

    with open(PORTS_MAP_FILE, "r") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            parts = line.split()
            if len(parts) != 2:
                continue
            lab, port = parts
            ports[lab] = int(port)

    print(f"[DISCOVERY] Ports carregados: {len(ports)}")
    return ports


def load_nodes_json():
    """
    Lê mk0_nodes.json com opções avançadas.
    """
    if not os.path.exists(NODES_FILE):
        print("[DISCOVERY] Arquivo mk0_nodes.json não encontrado.")
        return None

    with open(NODES_FILE, "r") as f:
        try:
            data = json.load(f)
            print("[DISCOVERY] mk0_nodes.json carregado com sucesso.")
            return data
        except Exception as e:
            print("[DISCOVERY] ERRO ao ler JSON:", e)
            return None


def autodiscover_minilabs():
    """
    Retorna uma lista final de MiniLabs detectados.
    """
    ports_map = load_ports_map()
    nodes_json = load_nodes_json()

    final_nodes = []

    if nodes_json and "nodes" in nodes_json:
        for node in nodes_json["nodes"]:
            if node["id"] in ports_map:
                final_nodes.append({
                    "id": node["id"],
                    "port": ports_map[node["id"]],
                    "ip": nodes_json.get("server_ip", "127.0.0.1")
                })

    print(f"[DISCOVERY] MiniLabs detectados: {len(final_nodes)}")
    return final_nodes


if __name__ == "__main__":
    # Teste manual
    labs = autodiscover_minilabs()
    print(labs)
