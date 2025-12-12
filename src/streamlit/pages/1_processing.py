import streamlit as st
from utils.ui import page_config, header, footer
import os

page_config("Traitement des données")
header("Traitement des données (EDA & Préprocessing)")

st.write("")




st.markdown("""
Les **résultats clés de l'analyse exploratoire du dataset Rakuten**.
L’objectif est d’identifier les problèmes structurels du texte et des images afin de construire un 
pipeline de **préprocessing multimodal** capable d’alimenter le modèle final.
""")

st.write("")




st.subheader(" 1. Données textuelles : descriptions souvent manquantes")

col1, col2 = st.columns([1,1.3])

with col1:
    st.markdown("""
    **Constat majeur :**
    - Plus de **35 %** des produits n’ont **pas de description**
    - Certaines catégories sont presque dépourvues de texte
    - Impact direct : difficulté de classer uniquement par texte

    **Conséquence :**
    Le modèle doit :
    - rester robuste au **texte minimal**
    - utiliser efficacement la **désignation**
    - considérer l’image comme **source complémentaire**
    """)

with col2:
    try:
        st.image("src/streamlit/assets/images/eda_descriptions_manquantes.png",
                 caption="Taux de descriptions manquantes",
                 use_container_width=True)
    except:
        st.info("Image 'eda_descriptions_manquantes.png' non trouvée")

st.write("")





st.subheader(" 2. Forte hétérogénéité des longueurs de description")

col1, col2 = st.columns([1.2,1])

with col1:
    st.image("src/streamlit/assets/images/eda_boxplot_description_longueurs.png",
             caption="Longueur des descriptions par catégorie",
             use_container_width=True)

with col2:
    st.markdown("""
    **Points clés :**
    - **Variabilité extrême**
    - Présence d’**outliers massifs**
    - Catégories très inégales  
    - Justifie :  
        - troncature  
        - normalisation  
        - nettoyage HTML  
        - pipeline spécifique pour CamemBERT  
    """)

st.write("")




st.subheader("Analyse des images (vision)")

st.markdown("""
- Dataset image **rechargé et vérifié**   
- Pipeline visuel appliqué sur les images valides
""")

col1, col2 = st.columns([1, 2])

with col1:
    st.metric(label="Total annonces", value="83 502")
    st.metric(label="Annonces avec image valide", value="44 163")
    st.metric(label="Annonces sans image valide", value="39 339")
    st.metric(
        label="Taux avec image",
        value=f"{44163 / 83502 * 100:.1f} %"
    )

with col2:
    try:
        st.image(
            "src/streamlit/assets/images/images_valides.png",
            caption="Échantillon d’images traitées (224×224, clean)",
            use_container_width=True,
        )
    except Exception:
        st.info("L’image d’échantillon des images traitées sera affichée ici.")

st.markdown("""
**Prétraitement visuel appliqué :**
-  Smart crop - recentrer sur le produit  
-  CLAHE - contraste amélioré  
-  Resize 224×224 - format homogène pour le modèle  
-  Beaucoup d’annonces **texte seul** - intérêt d’un modèle **multimodal**
""")

st.markdown("---")
footer()
