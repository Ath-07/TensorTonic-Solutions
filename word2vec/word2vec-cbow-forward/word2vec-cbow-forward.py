import torch
import torch.nn.functional as F

def cbow_forward(context_ids: torch.Tensor, target_id: int,
                 W_in: torch.Tensor, W_out: torch.Tensor) -> torch.Tensor:
    """
    Returns the scalar float64 CBOW cross-entropy loss.
    """
    h = W_in[context_ids].mean(dim=0)
    z = W_out @ h
    l = F.log_softmax(z, dim=0)
    return -l[target_id]
    pass