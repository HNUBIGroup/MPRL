"""Source-extracted pair representation and prediction head."""
import torch
import torch.nn as nn

class InteractionPredictor(nn.Module):
    def __init__(self, feature_dim: int = 128):
        super().__init__()
        input_dim = feature_dim * 4
        self.predictor = nn.Sequential(
            nn.Linear(input_dim, input_dim // 2), nn.ReLU(), nn.Dropout(0.2),
            nn.Linear(input_dim // 2, 1), nn.Sigmoid(),
        )

    def pair_features(self, mirna: torch.Tensor, drug: torch.Tensor) -> torch.Tensor:
        if mirna.shape != drug.shape:
            raise ValueError(f"Entity feature shapes differ: {mirna.shape} versus {drug.shape}")
        return torch.cat([mirna, drug, torch.abs(mirna - drug), mirna * drug], dim=1)

    def forward(self, mirna: torch.Tensor, drug: torch.Tensor) -> torch.Tensor:
        return self.predictor(self.pair_features(mirna, drug)).squeeze(-1)
