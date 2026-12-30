def best_slope(xs, ys):
    # xs, ys: the points, point i is (xs[i], ys[i])
    # return the slope of the line y = slope * x that fits them best
    total = 0
    weights = 0
    n = len(xs)
    for i in range(n):
        total += ys[i] * xs[i] 
        weights += xs[i]**2

    w = total / weights

    return w
