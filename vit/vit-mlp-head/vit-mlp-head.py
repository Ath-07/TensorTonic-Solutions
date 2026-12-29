import torch

def classification_head(encoder_output: torch.Tensor,
                        W_head: torch.Tensor) -> torch.Tensor:
    """
    Returns class logits with shape (B, C) and the dtype of encoder_output.
    """
    h = encoder_output[:, 0, :]
    eps = 1e-6
    var, mean = torch.var_mean(h, dim=-1, correction=0, keepdim=True)
    new_h = (h - mean) / ((var+eps)**(1/2))
    logits = new_h @ W_head
    return logits
    pass
