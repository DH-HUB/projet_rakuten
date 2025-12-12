import json
import torch
import numpy as np
from pathlib import Path
from transformers import CamembertModel, CamembertTokenizer
from src.api.logger import logger
from src.api.models.multimodal import MultiModalFusionNet


# CHEMINS PRINCIPAUX 

BASE_DIR = Path(__file__).resolve().parents[2]

TEXT_DIR = BASE_DIR / "models" / "camembert_finetune_full_cpu_safe"
MM_DIR   = TEXT_DIR / "mm_convnext_camembert"

EMB_DIR  = BASE_DIR / "data" / "processed" / "embeddings"
IDX_PATH = EMB_DIR / "image_index.csv"

IMAGE_DIR = BASE_DIR / "data" / "processed" / "images_processed"


# MODELES EN CACHE 

_mm_model = None
_cam_model = None
_tokenizer = None
_img_embeddings = None
_img_index = None


#  CHARGEMENT DES MODELES


def load_models():
    global _mm_model, _cam_model, _tokenizer

    logger.info(">>> Chargement des modèles texte + multimodal...")

    # Charger Camembert fine-tuné 
    _cam_model = CamembertModel.from_pretrained(str(TEXT_DIR))
    _tokenizer = CamembertTokenizer.from_pretrained(str(TEXT_DIR))

    #  Charger les poids multimodaux 
    mm_state_path = MM_DIR / "pytorch_model_mm.bin"
    if not mm_state_path.exists():
        raise FileNotFoundError(f"Checkpoint multimodal introuvable : {mm_state_path}")

    state_dict = torch.load(mm_state_path, map_location="cpu")

    # Reconstruire EXACTEMENT le modèle multimodal du Notebook 
    IMG_EMB_DIM = 768     #convnext_tiny
    NUM_LABELS  = 27       #27 classes Rakuten
    HIDDEN_DIM  = 512
    DROPOUT     = 0.1

    _mm_model = MultiModalFusionNet(
        text_model=CamembertModel.from_pretrained(str(TEXT_DIR)),
        img_emb_dim=IMG_EMB_DIM,
        num_labels=NUM_LABELS,
        hidden_dim=HIDDEN_DIM,
        dropout=DROPOUT
    )

    _mm_model.load_state_dict(state_dict)
    _mm_model.eval()

    logger.info(">>> Modèles chargés avec succès.")



# CHARGEMENT DES EMBEDDINGS IMAGES


def load_embeddings():
    global _img_embeddings, _img_index

    logger.info(">>> Chargement des embeddings images...")

    emb_path = EMB_DIR / "image_embeddings_convnext_tiny.npy"

    if not emb_path.exists():
        raise FileNotFoundError(f"Embeddings introuvables : {emb_path}")

    if not IDX_PATH.exists():
        raise FileNotFoundError(f"Index des images introuvable : {IDX_PATH}")

    _img_embeddings = np.load(emb_path)
    _img_index = np.loadtxt(IDX_PATH, delimiter=",", dtype=str)

    logger.info(">>> Embeddings images chargés.")




#     LECTURE DES LABELS


def get_labels():
    mapping_path = BASE_DIR / "src" / "api" / "data" / "category_mapping.json"

    if not mapping_path.exists():
        raise FileNotFoundError(f"Fichier mapping introuvable : {mapping_path}")

    with open(mapping_path, "r", encoding="utf-8") as f:
        raw = json.load(f)

    return {int(k): v for k, v in raw.items()}

#      LECTURE DES PRDTYPECODES


def get_prdtype_mapping():
    """
    Charge id_to_label depuis metadata_split.json pour obtenir le prdtypecode réel.
    """
    meta_path = BASE_DIR / "src" / "api" / "data" / "metadata_split.json"

    if not meta_path.exists():
        raise FileNotFoundError(f"metadata_split.json introuvable : {meta_path}")

    with open(meta_path, "r", encoding="utf-8") as f:
        meta = json.load(f)

    id_to_label = meta["id_to_label"]  # { "0": 10, "1": 40, ... }

    # on convertit les clés en int
    return {int(k): int(v) for k, v in id_to_label.items()}

#    RECHERCHE D’UNE IMAGE


def find_image_embedding(image_path: str):
    """
    Recherche robuste de l'image dans image_index.csv
    Retourne l'embedding associé.
    """
    global _img_embeddings, _img_index

    filename = Path(image_path).name

    # Comparer uniquement le basename du chemin CSV
    matches = [
        i for i, row in enumerate(_img_index)
        if Path(row).name == filename
    ]

    if len(matches) == 0:
        logger.warning(f"Image non trouvée dans image_index.csv : {filename}")
        return None

    img_idx = matches[0]
    return _img_embeddings[img_idx]




#    RENVOIE LES MODELES & EMBEDDINGS


def get_models():
    if _mm_model is None:
        load_models()

    if _img_embeddings is None:
        load_embeddings()

    return _mm_model, _cam_model, _tokenizer, _img_embeddings, _img_index
