import torch

def lstm_forward(X: torch.Tensor, W_f: torch.Tensor, W_i: torch.Tensor,
                 W_c: torch.Tensor, W_o: torch.Tensor, b_f: torch.Tensor,
                 b_i: torch.Tensor, b_c: torch.Tensor, b_o: torch.Tensor,
                 W_y: torch.Tensor, b_y: torch.Tensor) -> dict:
    """
    Returns a dictionary with outputs of shape (N, T, O), final_hidden_state of shape (N, H) and final_cell_state of shape (N, H), all with the dtype of X.
    """
    batch_size, seq_length, input_size = X.shape
    hidden_size = b_f.shape[0]

    h_t = torch.zeros(batch_size, hidden_size, dtype=X.dtype, device=X.device)
    c_t = torch.zeros_like(h_t)

    step_output = []

    for t in range(seq_length):
        joined = torch.cat([h_t, X[:, t, :]], dim=-1)
        
        f_t = torch.sigmoid(joined @ W_f.T + b_f)
        i_t = torch.sigmoid(joined @ W_i.T + b_i)
        c_tilda = torch.tanh(joined @ W_c.T + b_c)
        c_t = f_t * c_t + i_t * c_tilda
        o_t = torch.sigmoid(joined @ W_o.T + b_o)
        h_t = o_t * torch.tanh(c_t)

        y = h_t @ W_y.T + b_y
        step_output.append(y)

    outputs = torch.stack(step_output, dim=1)

    return {
        "outputs": outputs,
        "final_hidden_state": h_t,
        "final_cell_state": c_t
    }
    pass
