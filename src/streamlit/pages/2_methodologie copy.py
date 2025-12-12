import streamlit as st
from PIL import Image
from utils.ui import page_config, header, footer

page_config("Méthodologie – Rakuten Multimodal")
header("Méthodologie du pipeline")


st.markdown("### Pipeline complet du projet et modèle de fusion")

col_pipe, col_fusion = st.columns([2, 1])

with col_pipe:
    img_pipeline = Image.open("src/streamlit/assets/images/pipeline_ml_multimodal.png")
    st.image(img_pipeline, use_container_width=True, caption="Pipeline ML Multimodal")

with col_fusion:
    img_fusion = Image.open("src/streamlit/assets/images/architecture_fusion_multimodale.png")
    st.image(img_fusion, use_container_width=True, caption="Fusion texte + image")


    st.markdown(
        """
        <div class="card small-card">
            <h3>Notes orales – Fusion multimodale</h3>
            <ul>
                <li>CamemBERT génère un embedding texte (768 dim).</li>
                <li>ConvNeXt-Tiny produit un embedding image (768 dim).</li>
                <li>Les deux vecteurs sont concaténés → 1536 dim.</li>
                <li>Une couche dense aligne les représentations.</li>
                <li>Dropout → réduction du surapprentissage.</li>
                <li>MLP final → prédiction des 27 catégories.</li>
            </ul>
        </div>
        """,
        unsafe_allow_html=True
    )

st.markdown("---")

footer()
