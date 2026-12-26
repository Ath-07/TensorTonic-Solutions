import torch

def subsample_keep_probs(counts: torch.Tensor,
                         t: float = 1e-5) -> torch.Tensor:
    """
    Returns the float64 keep probability for every vocabulary word.
    """
    counts = counts / counts.sum()
    p = (t/counts)**(1/2)
    p = torch.clamp(p, max=1)
    return p
    pass