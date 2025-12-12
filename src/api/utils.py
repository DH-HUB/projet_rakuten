import os
import torch
import numpy as np
from transformers import CamembertTokenizer
from pathlib import Path
from src.api.errors import InvalidInputError
from src.api.logger import logger
from src.api.loaders import IMAGE_DIR   


def extract_text_embedding(tokenizer, cam_model, text: str):
    tokens = tokenizer(
        text,
        truncation=True,
        padding="max_length",
        max_length=128,
        return_tensors="pt",
    )
    with torch.no_grad():
        outputs = cam_model(**tokens)
        emb = outputs.last_hidden_state[:, 0, :]
    return emb.squeeze().numpy()


def normalize_image_name(image_path: str) -> str:
    """
    Nettoie le chemin fourni par Swagger :
    - garde uniquement le nom du fichier (ex: image_552067_product_930000.jpg)
    - évite les chemins WSL ou Windows
    """
    if image_path is None or image_path == "":
        return None

    #supprime le chemin et garde juste le nom du fichier
    fname = os.path.basename(image_path)

    return fname


def get_image_embedding(image_path, img_embeddings, img_index):
    """
    Retourne l'embedding d'une image à partir de son nom.
    Les embeddings sont pré-calculés : aucune image n'est chargée ici.
    """

    if image_path is None:
        logger.warning("Aucune image fournie — embedding nul utilisé.")
        return np.zeros(img_embeddings.shape[1], dtype=np.float32)

    # Nettoyage du chemin 
    fname = normalize_image_name(image_path)

    #Vérification dans la liste des embeddings connus
    if fname not in img_index:
        logger.warning(f"Image non trouvée dans image_index.csv : {fname}")
        return np.zeros(img_embeddings.shape[1], dtype=np.float32)

    #Récupérer l’indice correspondant
    idx = list(img_index).index(fname)
    return img_embeddings[idx]


def multimodal_predict(mm_model, text_emb, img_emb):
    """
    Effectue une prédiction multimodale et renvoie :
    - idx : l'identifiant interne de classe (0..26)
    - confidence : probabilité associée à cette classe
    """

    x_text = torch.tensor(text_emb).float().unsqueeze(0)
    x_img = torch.tensor(img_emb).float().unsqueeze(0)

    with torch.no_grad():
        logits = mm_model({"text_emb": x_text, "img_emb": x_img})

    proba = torch.softmax(logits, dim=1).numpy()[0]
    idx = int(np.argmax(proba))

    return idx, float(proba[idx])
