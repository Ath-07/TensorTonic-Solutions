import torch

def rnn_forward(X: torch.Tensor, h_0: torch.Tensor, W_xh: torch.Tensor,
                W_hh: torch.Tensor, b_h: torch.Tensor) -> dict:
    """
    Returns a dictionary with hidden_states of shape (N, T, H) and final_hidden_state of shape (N, H), both with the dtype of X.
    """
    hidden = h_0
    states = []

    T = X.shape[1]

    for step in range(T):
        x_t = X[:, step, :]

        hidden = torch.tanh(
            x_t @ W_xh.T +
            hidden @ W_hh.T +
            b_h
        )

        states.append(hidden)

    hidden_states = torch.stack(states, dim=1)

    return {
        "hidden_states": hidden_states,
        "final_hidden_state": hidden
    }
    pass
