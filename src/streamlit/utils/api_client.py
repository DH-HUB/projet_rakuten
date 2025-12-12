import requests

API_URL = "http://127.0.0.1:8000"

def predict_api(text: str, image_filename: str):
    """Appelle l'API FastAPI /predict_multimodal"""
    url = f"{API_URL}/predict_multimodal"

    payload = {
        "text": text,
        "image_path": image_filename
    }

    response = requests.post(url, json=payload)

    if response.status_code != 200:
        raise RuntimeError(f"Erreur API: {response.text}")

    return response.json()
