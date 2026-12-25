import torch

def bert_fine_tuning_step(hidden_states: torch.Tensor, labels: torch.Tensor,
                          classifier_W: torch.Tensor, classifier_b: torch.Tensor,
                          learning_rate: float) -> dict:
    """
    Returns new_classifier_W and new_classifier_b with the shapes of classifier_W and classifier_b and the dtype of hidden_states, and loss measured before the update as a 0-dimensional tensor with the dtype of hidden_states or a Python float.
    """
    z = hidden_states[:, 0, :] @ classifier_W + classifier_b
    log_prob = torch.log_softmax(z, dim=1)
    probs = torch.exp(log_prob)
    B = hidden_states.shape[0]
    loss = -log_prob[torch.arange(B), labels].mean()
    G = (probs - torch.nn.functional.one_hot(labels, num_classes=classifier_W.shape[1]).to(hidden_states.dtype)) / B
    grad_W = hidden_states[:, 0, :].T @ G
    grad_b = G.sum(dim=0)
    new_classifier_W = classifier_W - learning_rate * grad_W
    new_classifier_b = classifier_b - learning_rate * grad_b
    return {
        "new_classifier_W": new_classifier_W,
        "new_classifier_b": new_classifier_b,
        "loss": loss        
    }
    pass
