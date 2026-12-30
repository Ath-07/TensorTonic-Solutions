import torch

def vit_encoder_block(x: torch.Tensor, num_heads: int,
                      Wq: torch.Tensor, Wk: torch.Tensor, Wv: torch.Tensor,
                      Wo: torch.Tensor, W1: torch.Tensor, W2: torch.Tensor) -> torch.Tensor:
    """
    Returns the output of one pre-normalized ViT encoder block with shape (B, N, D) and the dtype of x.
    """
    B, N, D = x.shape
    head_dim = D // num_heads
    
    x_nor = torch.nn.functional.layer_norm(x, (D,), eps=1e-6)
    
    q = (x_nor @ Wq).reshape(B, N, num_heads, head_dim).transpose(1, 2)
    k = (x_nor @ Wk).reshape(B, N, num_heads, head_dim).transpose(1, 2)
    v = (x_nor @ Wv).reshape(B, N, num_heads, head_dim).transpose(1, 2)

    score = (q @ k.transpose(-2, -1)) / (head_dim ** (1/2))
    attention = torch.softmax(score, dim=-1) @ v
    A = attention.transpose(1, 2).reshape(B, N, D)
    
    y = x + A @ Wo
    y_norm = torch.nn.functional.layer_norm(y, (D,), eps=1e-6)

    hidden = y_norm @ W1
    hidden = torch.nn.functional.gelu(hidden, approximate="tanh")
    mlp_out = hidden @ W2

    z = y + mlp_out

    return z
    pass