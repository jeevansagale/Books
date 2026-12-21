#!/usr/bin/env python3
"""Train a small 2-D variational autoencoder on a synthetic Gaussian mixture."""
from __future__ import annotations
import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import torch
from torch import nn


class VAE(nn.Module):
    def __init__(self, latent_dim=2):
        super().__init__()
        self.encoder = nn.Sequential(nn.Linear(2, 32), nn.ReLU())
        self.mu = nn.Linear(32, latent_dim)
        self.logvar = nn.Linear(32, latent_dim)
        self.decoder = nn.Sequential(nn.Linear(latent_dim, 32), nn.ReLU(), nn.Linear(32, 2))

    def forward(self, x):
        h = self.encoder(x)
        mu, logvar = self.mu(h), self.logvar(h).clamp(-8.0, 8.0)
        std = torch.exp(0.5 * logvar)
        z = mu + std * torch.randn_like(std)
        return self.decoder(z), mu, logvar


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--epochs", type=int, default=160)
    ap.add_argument("--out", type=Path, default=Path("outputs/vae_toy"))
    args = ap.parse_args(); args.out.mkdir(parents=True, exist_ok=True)
    torch.manual_seed(42); np.random.seed(42)
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    n = 4000
    centers = torch.tensor([[-1.5, -1.0], [1.4, -0.8], [0.0, 1.5], [1.8, 1.7]], dtype=torch.float32)
    labels = torch.randint(0, len(centers), (n,))
    X = centers[labels] + 0.25 * torch.randn(n, 2)
    X = X.to(device)
    model = VAE().to(device)
    opt = torch.optim.Adam(model.parameters(), lr=1e-3)
    initial_loss = None
    for epoch in range(1, args.epochs + 1):
        perm = torch.randperm(n, device=device)
        total = 0.0
        model.train()
        for idx in perm.split(128):
            xb = X[idx]
            recon, mu, logvar = model(xb)
            recon_loss = ((recon - xb) ** 2).sum(dim=1).mean()
            kl = -0.5 * (1 + logvar - mu.pow(2) - logvar.exp()).sum(dim=1).mean()
            loss = recon_loss + 0.15 * kl
            if initial_loss is None: initial_loss = loss.item()
            opt.zero_grad(set_to_none=True); loss.backward(); opt.step()
            total += loss.item() * len(xb)
        if epoch in (1, 40, 80, 120, args.epochs):
            print(f"epoch={epoch:03d} loss={total / n:.4f}")
    model.eval()
    with torch.inference_mode():
        z = torch.randn(2000, 2, device=device)
        generated = model.decoder(z).cpu().numpy()
    original = X[:2000].detach().cpu().numpy()
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.2))
    axes[0].scatter(original[:, 0], original[:, 1], s=5, alpha=0.35)
    axes[0].set_title("Training mixture")
    axes[1].scatter(generated[:, 0], generated[:, 1], s=5, alpha=0.35)
    axes[1].set_title("VAE samples")
    for ax in axes: ax.set_xlabel("feature 1"); ax.set_ylabel("feature 2"); ax.set_aspect("equal", adjustable="datalim")
    fig.tight_layout(); fig.savefig(args.out / "vae_samples.pdf"); plt.close(fig)
    assert np.isfinite(generated).all()
    print(f"initial_batch_loss={initial_loss:.4f} final_epoch_loss={total / n:.4f}")
    print("Assertions: PASS")
    torch.save(model.state_dict(), args.out / "vae_toy.pt")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
