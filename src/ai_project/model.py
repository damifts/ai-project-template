"""Model definition (using HuggingFace Transformers)."""

import torch.nn as nn
from transformers import AutoModelForSequenceClassification

from ai_project.config import config


def get_model(pretrained_model_name: str | None = None) -> nn.Module:
    """Load a pretrained transformer model for sequence classification."""
    name = pretrained_model_name or config.model_name
    model = AutoModelForSequenceClassification.from_pretrained(name, num_labels=config.num_labels)
    return model  # type: ignore[return-value]
