import torch

def patch_embed(image: torch.Tensor, patch_size: int,
                W_proj: torch.Tensor, bias: torch.Tensor) -> torch.Tensor:
    """
    Returns patch embeddings with shape (B, N, D) and the dtype of image.
    """
    B, H, W, C = image.shape

    grid_h = H // patch_size
    grid_w = W // patch_size

    # Crop image to dimensions divisible by patch_size
    b = image[:, :grid_h * patch_size, :grid_w * patch_size, :]

    # Split image into patches
    b = b.reshape(
        B, grid_h, patch_size, grid_w, patch_size, C
    ).permute(0, 1, 3, 2, 4, 5)

    # Flatten each patch
    b = b.reshape(B, grid_h * grid_w, patch_size * patch_size * C)

    # Linear projection
    return b @ W_proj + bias
    pass