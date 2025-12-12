import torch
import torch.nn as nn


class MultiModalFusionNet(nn.Module):
    """
    Fusion Camembert + image (ConvNeXt embeddings)
    Compatible avec le training du notebook 8.
    """

    def __init__(self, text_model, img_emb_dim, num_labels, hidden_dim=512, dropout=0.1):
        super().__init__()

        # Le modèle Camembert chargé dans loaders.py
        self.text_model = text_model
        self.text_hidden = 768  # Taille des embeddings Camembert

        # Projections
        self.proj_text = nn.Linear(self.text_hidden, hidden_dim)
        self.proj_img = nn.Linear(img_emb_dim, hidden_dim)

        # Normalisation
        self.norm_text = nn.LayerNorm(hidden_dim)
        self.norm_img = nn.LayerNorm(hidden_dim)

        # Classif finale
        self.classifier = nn.Sequential(
            nn.ReLU(),
            nn.Linear(hidden_dim * 2, num_labels),
        )

        self.dropout = nn.Dropout(dropout)

    def forward(self, batch):
        """
        batch = {
            "text_emb": tensor (B x 768)  → direct depuis extract_text_embedding
            "img_emb":  tensor (B x D)
        }
        """

        # embeddings texte
        text_emb = batch["text_emb"]  # déjà un embedding CLS
        t = self.proj_text(text_emb)
        t = self.norm_text(t)

        # embeddings image
        img_emb = batch["img_emb"]
        i = self.proj_img(img_emb)
        i = self.norm_img(i)

        # Fusion simple concat
        z = torch.cat([t, i], dim=1)
        z = self.dropout(z)

        logits = self.classifier(z)
        return logits
