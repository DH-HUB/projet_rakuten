import streamlit as st
from utils.ui import page_config, header, footer

page_config("Conclusion et remerciement")
header("Conclusion et remerciement")


#  Analyse du meilleur modèle

st.subheader(" Analyse du meilleur modèle")

st.markdown(
    """
    Le **modèle multimodal CamemBERT + ConvNeXt-Tiny** est celui qui a obtenu les meilleurs résultats globaux.
    
    Il combine efficacement la **richesse du texte** et la **complémentarité visuelle** des images,
    assurant une meilleure stabilité des prédictions lorsque les descriptions sont courtes,
    ambiguës ou bruitées.
    """
)

st.divider()

# Conclusion générale 


col1, col2 = st.columns(2)

with col1:
    st.markdown(
        """
        <div style="padding:15px; border-radius:10px; background:#F0F7FF;">
            <h4 style="color:#0055A4;"> Robustesse</h4>
            Résiste au bruit et aux textes incomplets.
        </div>
        """,
        unsafe_allow_html=True,
    )


with col2:
    st.markdown(
        """
        <div style="padding:15px; border-radius:10px; background:#FFF6E8;">
            <h4 style="color:#C47F00;"> Interprétabilité</h4>
            Interprétable grâce à SHAP et performances supérieures.
        </div>
        """,
        unsafe_allow_html=True,
    )


st.markdown(
    """
    Grâce à ces points forts, le modèle constitue une base solide pour une future
    **industrialisation chez Rakuten** (catégorisation automatique, aide au vendeur,
    contrôle qualité).
    """
)

st.divider()


#  Limites et perspectives 


st.subheader(" Limites et perspectives")

pc1, pc2, pc3 = st.columns(3)

with pc1:
    st.markdown(
        """
        <div style="padding:15px; border-radius:10px; background:#FFF1F1;">
            <h4 style="color:#C00000;"> Limites techniques</h4>
            - Déséquilibre des catégories<br>
            - Images parfois absentes<br>
            - Probabilités à calibrer
        </div>
        """,
        unsafe_allow_html=True,
    )

with pc2:
    st.markdown(
        """
        <div style="padding:15px; border-radius:10px; background:#F3F0FF;">
            <h4 style="color:#5D3FD3;">Améliorations</h4>
            - Backbone visuel plus puissant<br>
            - Data augmentation ciblée<br>
            - Pipeline automatisé
        </div>
        """,
        unsafe_allow_html=True,
    )

with pc3:
    st.markdown(
        """
        <div style="padding:15px; border-radius:10px; background:#EFFFF9;">
            <h4 style="color:#00825A;"> Perspectives métier</h4>
            - Suggestion de catégorie<br>
            - Détection anomalies texte / image<br>
            - Score confiance exploitable
        </div>
        """,
        unsafe_allow_html=True,
    )


st.divider()


# Remerciements


st.markdown(
    """
    <h2 style="text-align:center;"> Remerciements</h2>
    <p style="text-align:center; font-size:18px;">
        Nous tenons à remercier chaleureusement <b>l’équipe pédagogique de Datascientest</b>,
        ainsi que <b>notre jury</b>, pour leur accompagnement, leurs retours constructifs
        et la qualité de l’encadrement tout au long du projet.<br><br>
        Ce projet a été réalisé dans le cadre de la formation 
        <b>DataScientest — Cohorte février 2025</b>.
    </p>
    """,
    unsafe_allow_html=True,
)

    
footer()
