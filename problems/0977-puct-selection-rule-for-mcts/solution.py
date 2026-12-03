import numpy as np

def puct_select(Q, N_children, P, N_parent, c_puct):
    """Return the index of the child maximizing the PUCT score."""
    one = np.ones(len(N_children))
    score = np.array(Q) + c_puct * np.array(P) * (N_parent)**(1/2)/(one + np.array(N_children))

    best_index = np.argmax(score)

    return best_index
