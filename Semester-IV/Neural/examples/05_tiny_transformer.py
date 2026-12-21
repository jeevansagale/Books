#!/usr/bin/env python3
"""Tiny decoder-only character Transformer for a toy corpus."""
from __future__ import annotations
import argparse
from pathlib import Path

import torch
from torch import nn
import torch.nn.functional as F

CORPUS = (
    "neural networks learn patterns from examples. attention mixes information. "
    "tokens are vectors. gradients update parameters. models learn from data. "
) * 90


class SelfAttention(nn.Module):
    def __init__(self, dim: int, heads: int, context: int):
        super().__init__()
        assert dim % heads == 0
        self.heads, self.head_dim = heads, dim // heads
        self.qkv = nn.Linear(dim, 3 * dim)
        self.proj = nn.Linear(dim, dim)
        self.register_buffer("causal", torch.tril(torch.ones(context, context, dtype=torch.bool)))

    def forward(self, x):
        b, t, c = x.shape
        q, k, v = self.qkv(x).chunk(3, dim=-1)
        def split(z): return z.view(b, t, self.heads, self.head_dim).transpose(1, 2)
        q, k, v = split(q), split(k), split(v)
        scores = q @ k.transpose(-2, -1) / (self.head_dim ** 0.5)
        scores = scores.masked_fill(~self.causal[:t, :t], float("-inf"))
        weights = F.softmax(scores, dim=-1)
        out = weights @ v
        out = out.transpose(1, 2).contiguous().view(b, t, c)
        return self.proj(out)


class Block(nn.Module):
    def __init__(self, dim: int, heads: int, context: int):
        super().__init__()
        self.ln1 = nn.LayerNorm(dim)
        self.attn = SelfAttention(dim, heads, context)
        self.ln2 = nn.LayerNorm(dim)
        self.ff = nn.Sequential(nn.Linear(dim, 4 * dim), nn.GELU(), nn.Linear(4 * dim, dim))

    def forward(self, x):
        x = x + self.attn(self.ln1(x))
        return x + self.ff(self.ln2(x))


class TinyGPT(nn.Module):
    def __init__(self, vocab: int, context: int = 24, dim: int = 64, heads: int = 4):
        super().__init__()
        self.context = context
        self.token = nn.Embedding(vocab, dim)
        self.position = nn.Embedding(context, dim)
        self.blocks = nn.Sequential(Block(dim, heads, context), Block(dim, heads, context))
        self.ln = nn.LayerNorm(dim)
        self.head = nn.Linear(dim, vocab)

    def forward(self, idx, targets=None):
        b, t = idx.shape
        x = self.token(idx) + self.position(torch.arange(t, device=idx.device))[None, :, :]
        logits = self.head(self.ln(self.blocks(x)))
        loss = None if targets is None else F.cross_entropy(logits.reshape(-1, logits.size(-1)), targets.reshape(-1))
        return logits, loss

    @torch.no_grad()
    def generate(self, idx, count: int):
        self.eval()
        for _ in range(count):
            ctx = idx[:, -self.context:]
            logits, _ = self(ctx)
            next_id = torch.multinomial(F.softmax(logits[:, -1, :], dim=-1), num_samples=1)
            idx = torch.cat([idx, next_id], dim=1)
        return idx


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--steps", type=int, default=300)
    ap.add_argument("--out", type=Path, default=Path("outputs/tiny_transformer"))
    args = ap.parse_args(); args.out.mkdir(parents=True, exist_ok=True)
    torch.manual_seed(42)
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    vocab_chars = sorted(set(CORPUS))
    stoi = {ch: i for i, ch in enumerate(vocab_chars)}
    itos = {i: ch for ch, i in stoi.items()}
    data = torch.tensor([stoi[ch] for ch in CORPUS], dtype=torch.long, device=device)
    split = int(0.9 * len(data)); train_data, val_data = data[:split], data[split:]
    context, batch_size = 24, 32

    def get_batch(source):
        starts = torch.randint(0, len(source) - context - 1, (batch_size,), device=device)
        x = torch.stack([source[i:i + context] for i in starts])
        y = torch.stack([source[i + 1:i + context + 1] for i in starts])
        return x, y

    model = TinyGPT(len(vocab_chars), context=context).to(device)
    optimizer = torch.optim.AdamW(model.parameters(), lr=2e-3)
    first_loss = None
    for step in range(args.steps + 1):
        model.train()
        xb, yb = get_batch(train_data)
        _, loss = model(xb, yb)
        if first_loss is None: first_loss = loss.item()
        optimizer.zero_grad(set_to_none=True); loss.backward(); optimizer.step()
        if step % 100 == 0:
            model.eval()
            with torch.inference_mode():
                xv, yv = get_batch(val_data)
                _, val_loss = model(xv, yv)
            print(f"step={step:03d} train_loss={loss.item():.4f} val_loss={val_loss.item():.4f}")
    model.eval()
    prompt = torch.tensor([[stoi[ch] for ch in "neural"]], dtype=torch.long, device=device)
    sample = model.generate(prompt, 80)[0].tolist()
    generated = "".join(itos[i] for i in sample)
    with torch.inference_mode():
        logits, _ = model(torch.randint(len(vocab_chars), (batch_size, context), device=device))
    print(f"input_shape={(batch_size, context)} logits_shape={tuple(logits.shape)} vocab={len(vocab_chars)}")
    print(f"sample: {generated[:100]}")
    assert logits.shape == (batch_size, context, len(vocab_chars))
    assert loss.item() < first_loss
    torch.save({"state_dict": model.state_dict(), "stoi": stoi, "itos": itos, "context": context}, args.out / "tiny_gpt.pt")
    print("Assertions: PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
