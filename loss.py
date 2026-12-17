def MSE(p, y):
    error = 0
    for i in range(len(y)):
        error += (p[i] - y[i]) ** 2
    error /= len(y)
    return error