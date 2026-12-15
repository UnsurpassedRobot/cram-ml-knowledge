def flip(X):
    flipped = []
    for w in range(len(X[0])):
        flipped_row = []
        for i in range(len(X)):
            flipped_row.append(X[i][w])
        flipped.append(flipped_row)
    return flipped