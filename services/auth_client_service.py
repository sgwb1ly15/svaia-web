import requests
import os

API_URL = os.environ.get("API_URL", "https://sgwb1ly152.pythonanywhere.com/api")

def login_api(username, password):
    try:
        res = requests.post(f"{API_URL}/auth/login", json={"username": username, "password": password})
        if res.status_code == 200:
            return res.json(), None
        return None, "Credenciales inválidas"
    except Exception as e:
        return None, f"Error API: {str(e)}"
