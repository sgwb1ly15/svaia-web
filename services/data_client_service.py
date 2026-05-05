import requests
import os

API_URL = os.environ.get("API_URL", "https://sgwb1ly152.pythonanywhere.com/api")

def get_recursos(token):
    try:
        res = requests.get(f"{API_URL}/recursos", headers={"Authorization": f"Bearer {token}"})
        if res.status_code == 200:
            return res.json()
    except Exception:
        pass
    return []
