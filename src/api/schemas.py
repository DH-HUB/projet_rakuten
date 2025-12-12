from pydantic import BaseModel

class PredictRequest(BaseModel):
    text: str
    image_path: str | None = None

class PredictResponse(BaseModel):
    prdtypecode: int # le prdtypecode 
    category_label: str # nom catégorie 
    internal_label_id: int # l’id interne du modèle 0-26
    confidence: float

