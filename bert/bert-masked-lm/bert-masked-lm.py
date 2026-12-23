import torch

def apply_mlm_mask(token_ids: torch.Tensor, mask_positions: torch.Tensor,
                   replace_probs: torch.Tensor, random_tokens: torch.Tensor,
                   mask_token_id: int = 103) -> dict:
    """
    Returns masked_ids and labels as int64 tensors with the shape of token_ids in a dictionary.
    """
    masked_ids = token_ids.clone()

    mask_indices = mask_positions & (replace_probs < 0.8)

    random_indices = mask_positions & (replace_probs >= 0.8) & (replace_probs < 0.9)

    masked_ids[mask_indices] = mask_token_id
    masked_ids[random_indices] = random_tokens[random_indices]

    labels = torch.where(mask_positions, token_ids, -100)

    return {
        "masked_ids": masked_ids,
        "labels": labels
    }
    
    pass
