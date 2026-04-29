"""Training loop (minimal example using PyTorch)."""

import logging
from datetime import datetime

import torch
import torch.nn.functional as F
from torch.utils.data import DataLoader, TensorDataset
from tqdm import tqdm

from ai_project.config import config
from ai_project.model import get_model

logger = logging.getLogger(__name__)


def train() -> None:
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    logger.info("Using device: %s", device)

    # Dummy data – replace with your DataLoader
    x = torch.randn(100, 3)  # random features
    y = torch.randint(0, 2, (100,))
    dataset = TensorDataset(x, y)
    loader = DataLoader(dataset, batch_size=config.batch_size, shuffle=True)

    model = get_model("bert-base-uncased")  # fallback, non utile per dati random
    model.to(device)
    optimizer = torch.optim.AdamW(model.parameters(), lr=config.learning_rate)

    model.train()
    for epoch in range(config.num_epochs):
        total_loss = 0.0
        for batch_x, batch_y in tqdm(loader, desc=f"Epoch {epoch + 1}"):
            batch_x, batch_y = batch_x.to(device), batch_y.to(device)
            optimizer.zero_grad()
            outputs = model(inputs_embeds=batch_x.unsqueeze(1))  # esempio artificiale
            logits = outputs.logits[:, 0, :]  # adatto per shape
            loss = F.cross_entropy(logits, batch_y)
            loss.backward()
            optimizer.step()
            total_loss += loss.item()

        avg_loss = total_loss / len(loader)
        logger.info("Epoch %d/%d - Loss: %.4f", epoch + 1, config.num_epochs, avg_loss)

    # Save model
    config.models_dir.mkdir(exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    model_path = config.models_dir / f"model_{timestamp}.pt"
    torch.save(model.state_dict(), model_path)
    logger.info("Model saved to %s", model_path)
