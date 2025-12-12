import streamlit as st
import sys
import os
import requests
from PIL import Image
import tempfile
from utils.ui import page_config, header, footer
from utils.api_client import API_URL

page_config("Rakuten Multimodal Classification – DataScientest")
header("Rakuten Multimodal Classification – DataScientest")

st.markdown(
    """
Cette application présente le projet de **classification multimodale de produits Rakuten France**,  
réalisé dans le cadre de la formation **DataScientest – Cohorte février 2025 Datascientist**.
  
"""
)
st.markdown("---")

st.markdown(
    """
<div style="max-width: 900px; margin: 0 auto 30px auto;">
  <div style="
      background-color:#a4f0f0;
      border:2px solid #000000;
      padding:16px 24px;
      border-radius:10px;
      font-size:14px;
      ">
    <h2 style="color:#d00000; text-align:center; margin-top:0; margin-bottom:14px;">
      DATASET RAKUTEN CHALLENGE
    </h2>
    <ul>
      <li>Dataset du challenge <strong>Rakuten France Multimodal Product Data Classification</strong> (Challenge Data – ENS).</li>
      <li>Données réelles d’e-commerce Rakuten France : annonces produits multi-catégories.</li>
      <li>Chaque annonce contient : identifiant produit, titre, description textuelle et, lorsque disponible, une image associée.</li>
      <li>Fichiers fournis : jeu d’entraînement (annonces + labels), jeu de test et archive d’images produits.</li>
    </ul>
    <p style="margin-top:10px;">
      Lien : <a href="https://challengedata.ens.fr/challenges/35" target="_blank">Rakuten Data Challenge – ENS</a>
    </p>
  </div>
</div>
""",
    unsafe_allow_html=True,
)


footer()
