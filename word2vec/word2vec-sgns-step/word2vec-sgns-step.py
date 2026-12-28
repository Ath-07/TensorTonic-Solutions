import torch

def sgns_sgd_step(W_in: torch.Tensor, W_out: torch.Tensor,
                  center_id: int, pos_id: int,
                  neg_ids: torch.Tensor, lr: float) -> dict:
    """
    Returns updated W_in and W_out float64 tensors in a dictionary.
    """
    v_c = W_in[center_id].clone()
    u_o = W_out[pos_id].clone()    

    s_o = torch.dot(u_o, v_c)
    grad_pos = (torch.sigmoid(s_o) - 1.0) * v_c

    grad_out = {pos_id: grad_pos.clone()}
    grad_center = (torch.sigmoid(s_o) - 1.0) * u_o

    for neg_id in neg_ids.tolist():
        u_i = W_out[neg_id].clone()

        s_i = torch.dot(u_i, v_c)
        sigmoid_si = torch.sigmoid(s_i)

        grad_neg = sigmoid_si * v_c
        grad_center += sigmoid_si * u_i

        if neg_id in grad_out:
            grad_out[neg_id] += grad_neg
        else:
            grad_out[neg_id] = grad_neg.clone()

    W_in_new = W_in.clone()
    W_out_new = W_out.clone()

    W_in_new[center_id] -= lr * grad_center

    for token_id, gradient in grad_out.items():
        W_out_new[token_id] -= lr * gradient

    return {
        "W_in": W_in_new.to(torch.float64),
        "W_out": W_out_new.to(torch.float64)
    }
    pass