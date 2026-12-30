def shadow(arrow, direction):
    # arrow, direction: [across, up], e.g. [3, 4] and [1, 0]
    # return how far the arrow's shadow reaches along the direction
    # (negative if it falls backward)
    import numpy as np

    magnitude = np.dot(arrow,direction)

    distance = (direction[0]**2 + direction[1]**2)**(0.5)
    return magnitude/distance
