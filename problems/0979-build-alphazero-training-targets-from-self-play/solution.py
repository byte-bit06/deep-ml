import numpy as np

def build_alphazero_targets(trajectories):
    """
    Convert self-play trajectories into AlphaZero training tuples.

    Args:
        trajectories: list of dicts with keys 'states', 'visits', 'winner'.

    Returns:
        List of [state, pi_target, z_target] training tuples.
    """

    training = []
    for trajectorie in trajectories:

        for i in range(len(trajectorie['states'])):
            vsum = sum(trajectorie['visits'][i])
            normalised = [float(x)/vsum for x in trajectorie['visits'][i]] if vsum > 0 else [0.0]*len(trajectorie['visits'][i])

            training.append([
                trajectorie['states'][i],
                normalised,
                float(trajectorie['winner'])*((-1)**i)])


    return training

