import requests
import socket
import platform
import psutil


class Mk0HubClient:
    HUB_URL = "http://142.44.227.89:8080"

    # -------------------------------------------------------
    # REGISTRO
    # -------------------------------------------------------
    def register_node(self, instance_id=None):
        hostname = socket.gethostname()

        # Detecta CPU e RAM reais
        cpu_name = platform.processor() or "unknown"
        ram_gb = round(psutil.virtual_memory().total / (1024 ** 3), 2)

        payload = {
            "user_id": "main_user",
            "role": "mk0_lab",
            "hostname": hostname,
            "instance_id": instance_id,
            "description": "Mk0 Evolution Node",
            "cpu": cpu_name,
            "ram_gb": ram_gb,
            "gpu": None,
            "tags": ["mk0", "evolver"]
        }

        url = f"{self.HUB_URL}/installer/register"
        r = requests.post(url, json=payload, timeout=10)
        r.raise_for_status()
        return r.json()

    # -------------------------------------------------------
    # HEARTBEAT
    # -------------------------------------------------------
    def send_heartbeat(self, instance_id, instance_token, payload):
        url = f"{self.HUB_URL}/sync/heartbeat"

        payload2 = {
            "instance_id": instance_id,
            "instance_token": instance_token,
            "cpu_load": payload.get("cpu_load"),
            "ram_used_gb": payload.get("ram_used_gb"),
            "extra": payload.get("extra", {})
        }

        r = requests.post(url, json=payload2, timeout=10)
        r.raise_for_status()
        return r.json()

    # -------------------------------------------------------
    # SYNC PULL
    # -------------------------------------------------------
    def sync_pull(self, instance_id, instance_token, project, channel, since_version):
        url = f"{self.HUB_URL}/sync/pull"

        params = {
            "instance_id": instance_id,
            "instance_token": instance_token,
            "user_id": "main_user",
            "project": project,
            "channel": channel,
            "since_version": since_version,
        }

        r = requests.get(url, params=params, timeout=10)
        r.raise_for_status()
        return r.json()

    # -------------------------------------------------------
    # SYNC PUSH
    # -------------------------------------------------------
    def sync_push(self, instance_id, instance_token, project, channel, payload):
        url = f"{self.HUB_URL}/sync/push"

        payload2 = {
            "instance_id": instance_id,
            "instance_token": instance_token,
            "user_id": "main_user",
            "project": project,
            "channel": channel,
            "payload": payload,
        }

        r = requests.post(url, json=payload2, timeout=10)
        r.raise_for_status()
        return r.json()
