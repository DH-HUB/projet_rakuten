import streamlit as st
import os

# --------------------------------------------------------------
# Chargement du CSS global
# --------------------------------------------------------------
def load_css():
    CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
    ROOT_DIR = os.path.dirname(os.path.dirname(CURRENT_DIR))
    css_file = os.path.join(ROOT_DIR, "streamlit", "utils", "style.css")

    if os.path.exists(css_file):
        with open(css_file) as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)


# --------------------------------------------------------------
# Configuration de page
# --------------------------------------------------------------
def page_config(title: str):
    st.set_page_config(
        page_title=title,
        page_icon="https://upload.wikimedia.org/wikipedia/commons/thumb/1/19/Rakuten_R_logo.svg/512px-Rakuten_R_logo.svg.png",
        layout="wide",
    )
    load_css()
    sidebar_menu()


# --------------------------------------------------------------
# Header automatique avec logo Rakuten
# --------------------------------------------------------------
def header(title: str):
    rakuten_logo_url = "https://upload.wikimedia.org/wikipedia/commons/thumb/4/4c/Rakuten_Global_Brand_Logo.svg/512px-Rakuten_Global_Brand_Logo.svg.png"

    st.markdown(
        f"""
        <img src="{rakuten_logo_url}" class="no-resize" style="width:140px; margin-bottom:-20px; margin-top:-10px;margin-left:-10px;">
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        f"<h1 style='font-weight: bold;'>{title}</h1>",
        unsafe_allow_html=True
    )


# --------------------------------------------------------------
# Footer automatique (apparaît sur toutes les pages)
# --------------------------------------------------------------
def footer():
    
    html_footer = """
<div style="
    background-color:#E6F7F8;
    padding:18px 10px;
    border-radius:8px;
    margin-top:25px;
    margin-bottom:5px;
    text-align:center;
    font-size:13px;
    color:#4A4A4A;
    line-height:1.5;
    border:1px solid #d3f0f3;
">
    <span style="font-weight:600;">
        © 2025 — Projet Multimodal Rakuten France
    </span>
    <br>
    Réalisé dans le cadre de la formation DataScientest — Cohorte Février 2025
    <br>
    <span style="font-size:12px;">
        Équipe projet : Hakima Djermouni • David Kurban • Isabelle Rogie
    </span>
</div>
"""
    st.markdown(html_footer, unsafe_allow_html=True)

# --------------------------------------------------------------
# Barre de navigation automatique (sidebar)
# --------------------------------------------------------------
def sidebar_menu():

    with st.sidebar:

        ds_logo = "https://datascientest.fr/train/assets/logo_datascientest.png"

        st.markdown(
            f'<img src="{ds_logo}" class="no-resize" style="width:100%;">',
            unsafe_allow_html=True
        )


        menu_items = [
            ("", "Accueil", "Vue générale du projet"),
            ("processing", "Preprocessing", "Traitement des données"),
            ("methodologie", "Méthodologie", "Pipeline complet"),
            ("resultats", "Résultats", "Métriques & matrice de confusion"),
            ("predictions", "Prédictions", "Tester le modèle"),
            ("conclusion", "Conclusion", "Conclusion & remerciement"),
        ]


        for page, title, desc in menu_items:
            st.markdown(
                f"""<div class="sidebar-item">
<a href="/{page}" target="_self">{title}</a>
<span class="sidebar-desc">{desc}</span>
</div>""",
                unsafe_allow_html=True,
            )

        st.markdown("---")

        st.markdown("### Équipe projet")
        st.markdown("""
        - David **KURBAN**  
        - Isabelle **ROGIE**  
        - Hakima **DJERMOUNI**
        """)

        st.markdown("""
        <img src="https://github.githubassets.com/assets/GitHub-Mark-ea2971cee799.png"
            width="22" style="vertical-align: middle; margin-right: 6px;">
        <a href="https://github.com/DataScientest-Studio/fev25cds_rakuten/tree/main"
            target="_blank" style="text-decoration:none;">
            GitHub du projet
        </a>
        """, unsafe_allow_html=True)
