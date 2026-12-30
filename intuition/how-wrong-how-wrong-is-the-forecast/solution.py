def wrongness(forecast, actual):
    # forecast, actual: temperatures, one per day
    # return how wrong the forecast was (0 = perfect)
    import numpy as np

    forecast = np.array(forecast)
    actual = np.array(actual)

    results = np.abs(actual - forecast)**2

    return np.sum(results)/len(actual)
