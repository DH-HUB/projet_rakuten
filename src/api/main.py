from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from src.api.schemas import PredictRequest, PredictResponse
from src.api.loaders import get_models, get_labels, get_prdtype_mapping
from src.api.utils import extract_text_embedding, get_image_embedding, multimodal_predict
from src.api.logger import logger




app = FastAPI(
    title="Rakuten Multimodal API",
    description="Classification multimodale texte + image (Camembert + ConvNeXt Tiny)",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/info")
def info():
    labels = get_labels()
    return {
        "model": "Multimodal Camembert + ConvNeXt-Tiny",
        "classes": len(labels),
        "labels": labels,
        "mode": "inference",
    }


from src.api.loaders import get_prdtype_mapping

@app.post("/predict_multimodal", response_model=PredictResponse)
def predict(req: PredictRequest):

    mm_model, cam_model, tokenizer, img_emb, img_idx = get_models()
    labels = get_labels()  #nom lisible de catégorie (0..26)
    id_to_prdtype = get_prdtype_mapping()  #prdtypecode réel Rakuten

    logger.info(f"[PREDICT] Texte reçu: '{req.text[:60]}...'")

    #Embedding texte
    text_emb = extract_text_embedding(tokenizer, cam_model, req.text)

    #Embedding img
    img_embedding = get_image_embedding(req.image_path, img_emb, img_idx)

    #Prédiction interne
    internal_id, confidence = multimodal_predict(
        mm_model,
        text_emb,
        img_embedding
    )

    #Mapping vers prdtypecode réel
    prdtypecode = id_to_prdtype[internal_id]

    #Nom humain lisible de la catégorie
    category_label = labels[internal_id]

    #réponse finale 
    return PredictResponse(
        prdtypecode=prdtypecode,
        category_label=category_label,
        internal_label_id=internal_id,
        confidence=confidence,
    )
