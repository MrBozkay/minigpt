import torch.nn as nn

from .normalization import LayerNorm
from .mlp import MLP
from .attention import MultiHeadAttention


class DecoderBlock(nn.Module):
  def __init__(self, embedding_dim, num_heads, context_length):
    super().__init__()

    self.self_attention = MultiHeadAttention(embedding_dim, embedding_dim, context_length, num_heads, dropout_rate=0.5)
    self.norm1 = LayerNorm(embedding_dim)
    self.mlp = MLP(embedding_dim, embedding_dim)
    self.norm2 = LayerNorm(embedding_dim)

  def forward(self, x):
    res = self.norm1(x)

    x = self.self_attention(x)
    x = self.norm1(x)

    x = x + res

    res = self.norm2(x)
    x = self.mlp(x)
    x = self.norm2(x)

    x = x + res

    return x
