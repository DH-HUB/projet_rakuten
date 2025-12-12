import streamlit as st
from PIL import Image
from utils.ui import page_config, header, footer

page_config("Méthodologie – Rakuten Multimodal")
header("Méthodologie du pipeline")


col_pipe, col_right = st.columns([2, 1])

with col_right:
    # Carte anciens modèles
    st.markdown(
        """
        <div class="card small-card">
            <h3>Modèles testés (résumé)</h3>
            <ul>
                <li><b>Texte – Baseline</b> : TF-IDF + Régression Logistique</li>
                <li><b>Images – Baselines</b> : EfficientNet-B0 / ConvNeXt (image seule)</li>
                <li><b>Texte – Modèle avancé</b> : CamemBERT-base fine-tuné</li>
                <li><b>Modèle final</b> : Fusion CamemBERT + ConvNeXt</li>
            </ul>
            <p style="font-size: 0.85rem;">
                Tous les modèles utilisent le même split train/validation
                (stratifié, <b>random seed = 42</b>).
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Image de la fusion multimodale juste en dessous
    st.markdown("#### Modèle final : fusion texte + image (late fusion)")
    img_fusion = Image.open("src/streamlit/assets/images/architecture_fusion_multimodale.png")
    st.image(img_fusion, use_container_width=True, caption="Fusion texte + image")

st.markdown("---")

footer()
