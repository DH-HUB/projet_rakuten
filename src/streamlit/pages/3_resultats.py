import streamlit as st
from utils.ui import page_config, header, footer

page_config("Résultats du modèle")
header("Résultats du modèle")

st.markdown("""
La matrice montre la répartition des bonnes prédictions diagonale et des erreurs.
Elle met en évidence les catégories parfois confondues, notamment dans les classes proches.
""")
st.markdown("##  Matrice de confusion")
from PIL import Image
import base64


with open("src/streamlit/assets/images/matrice_confusion.png", "rb") as f:
    img_bytes = f.read()


img_b64 = base64.b64encode(img_bytes).decode()


st.markdown(
    f"""
    <img src="data:image/png;base64,{img_b64}" class="no-resize">
    """,
    unsafe_allow_html=True
)



st.markdown("""
On observe un bon équilibre entre précision et rappel.
Certaines classes difficiles (faible support) présentent un score F1 plus faible.
""")
st.markdown("##  Rapport de classification")

col_left, col_right = st.columns([1, 1])  


with col_left:
    with open("src/streamlit/assets/images/rapport_classification.png", "rb") as f:
        img_bytes = f.read()
    img_b64 = base64.b64encode(img_bytes).decode()

    st.markdown(
        f"""
        <img src="data:image/png;base64,{img_b64}" class="no-resize">
        """,
        unsafe_allow_html=True
    )


with col_right:
    with open("src/streamlit/assets/images/loss_plot.png", "rb") as f:
        img_bytes = f.read()
    img_b64 = base64.b64encode(img_bytes).decode()

    st.markdown(
        f"""
        <img src="data:image/png;base64,{img_b64}" class="no-resize">
        """,
        unsafe_allow_html=True
    )


st.markdown("###  Importance SHAP — Texte")
st.markdown("""
Ce graphique montre dans quelle mesure les *tokens textuels* 
(marque, matériau, couleur, forme…) influencent la prédiction.  
Une barre haute indique que la modalité **texte** contribue fortement à la décision.
""")

from PIL import Image

img = Image.open("src/streamlit/assets/images/shap_importance_modalites.png")
st.image(img, width=700)





st.markdown("###  Importance SHAP — TEXTE")
st.markdown("""

""")

from PIL import Image
import base64


with open("src/streamlit/assets/images/shap_text_explanations.png", "rb") as f:
    img_bytes = f.read()


img_b64 = base64.b64encode(img_bytes).decode()


st.markdown(
    f"""
    <img src="data:image/png;base64,{img_b64}" class="no-resize">
    """,
    unsafe_allow_html=True
) 

    
footer()
