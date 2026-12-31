import math
import torch

def vit_forward(image: torch.Tensor, patch_size: int, num_heads: int,
                W_patch: torch.Tensor, patch_bias: torch.Tensor,
                cls_token: torch.Tensor, pos_embed: torch.Tensor,
                encoder_weights: list, W_head: torch.Tensor) -> torch.Tensor:
    """
    Returns Vision Transformer logits with shape (B, C) and the dtype of image.
    """
    B, H, W, C_in = image.shape
    P = patch_size
    D = W_patch.shape[1]

    n_h = H // P
    n_w = W // P

    patches = image[:, :n_h*P, :n_w*P, :]
    patches = patches.reshape(B, n_h, P, n_w, P, C_in)
    patches = patches.permute(0, 1, 3, 2, 4, 5)
    patches = patches.reshape(B, n_h * n_w, P * P * C_in)

    tokens = patches @ W_patch + patch_bias
    tokens = torch.cat((cls_token.expand(B, 1, D), tokens), dim=1)
    tokens = tokens + pos_embed

    dh = D // num_heads

    for block in encoder_weights:
        norm_tokens = torch.nn.functional.layer_norm(tokens, (D,), eps=1e-6)
        Q = norm_tokens @ block["Wq"]
        K = norm_tokens @ block["Wk"]
        V = norm_tokens @ block["Wv"]
        T = tokens.shape[1]
        Q = Q.reshape(B, T, num_heads, dh).transpose(1, 2)
        K = K.reshape(B, T, num_heads, dh).transpose(1, 2)
        V = V.reshape(B, T, num_heads, dh).transpose(1, 2)
        scores = (Q @ K.transpose(-2, -1)) / math.sqrt(dh)
        attention = torch.softmax(scores, dim=-1)
        attended = attention @ V
        attended = attended.transpose(1, 2).reshape(B, T, D)
        y = tokens + attended @ block["Wo"]
        ff_input = torch.nn.functional.layer_norm(y, (D,), eps=1e-6)
        hidden = ff_input @ block["W1"]
        hidden =torch.nn.functional.gelu(hidden, approximate="tanh")
        tokens = y + hidden @ block["W2"]

    cls_output = torch.nn.functional.layer_norm(tokens[:, 0, :], (D,), eps=1e-6)

    logits = cls_output @ W_head

    return logits
        