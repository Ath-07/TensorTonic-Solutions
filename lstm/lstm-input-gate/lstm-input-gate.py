import torch

def input_gate(h_prev: torch.Tensor, x_t: torch.Tensor,
               W_i: torch.Tensor, b_i: torch.Tensor,
               W_c: torch.Tensor, b_c: torch.Tensor) -> dict:
    """
    Returns a dictionary with input_gate and candidate_state, each with the shape and dtype of h_prev.
    """
    concat = torch.cat([h_prev, x_t], dim=-1)
    mid1 = concat @ W_i.T + b_i
    mid2 = concat @ W_c.T + b_c
    ig = torch.sigmoid(mid1)
    cs = torch.tanh(mid2)
    ans = {}
    ans["input_gate"] = ig
    ans["candidate_state"] = cs
    return ans
    pass