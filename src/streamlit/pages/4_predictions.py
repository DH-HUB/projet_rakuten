import streamlit as st
import requests
from PIL import Image
import tempfile
from utils.api_client import API_URL
from utils.ui import page_config, header, footer

page_config("Prédiction Multimodale")
header("Prédiction Multimodale")

# Choix du mode
mode = st.radio(
    "Type de prédiction souhaité :",
    ["Multimodale (Texte + Image)", "Texte seul", "Image seule"]
)

designation = None
description = None
uploaded_img = None
full_text = ""

# Zone texte
if mode in ["Multimodale (Texte + Image)", "Texte seul"]:
    designation = st.text_input("Désignation du produit")
    description = st.text_area("Description du produit")

    if designation and description:
        full_text = f"{designation}. {description}"
    elif designation:
        full_text = designation
    elif description:
        full_text = description

# Upload image
if mode in ["Multimodale (Texte + Image)", "Image seule"]:
    uploaded_img = st.file_uploader("Image du produit", type=["jpg", "jpeg", "png"])

# Bouton prédire
if st.button("Prédire"):

    if mode == "Multimodale (Texte + Image)" and (not full_text or not uploaded_img):
        st.error("Veuillez fournir une désignation/description ET une image.")
        st.stop()

    if mode == "Texte seul" and not full_text:
        st.error("Veuillez entrer une désignation ou une description.")
        st.stop()

    if mode == "Image seule" and not uploaded_img:
        st.error("Veuillez uploader une image.")
        st.stop()

    img_path = None
    if uploaded_img:
        with tempfile.NamedTemporaryFile(delete=False, suffix=".jpg") as tmp:
            tmp.write(uploaded_img.read())
            img_path = tmp.name

    payload = {
        "text": full_text if full_text else "",
        "image_path": img_path if img_path else ""
    }

    res = requests.post(f"{API_URL}/predict_multimodal", json=payload)

    if res.status_code != 200:
        st.error("Erreur API : " + res.text)
        st.stop()

    pred = res.json()

    # ----- AFFICHAGE -----
    st.success(
        f"Catégorie : **{pred['category_label']}**\n\n"
        f"prdtypecode : **{pred['prdtypecode']}**\n\n"
        f"Label interne du modèle : **{pred['internal_label_id']}**"
    )

    st.metric("Confiance", f"{pred['confidence']:.2f}")

    if img_path:
        st.image(Image.open(img_path), caption="Image utilisée pour la prédiction", use_column_width=True)

footer()
