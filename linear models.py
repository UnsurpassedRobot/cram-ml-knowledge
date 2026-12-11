class LinearRegression:
    def __init__(self, learn_rate, epochs, batch_size):
        self.w - []
        self.b = 0
        self.l = learn_rate
        self.e = epochs
        self.batch_size = batch_size
    def predict(self, X):
        predictions = []
        for i in range(len(X)):
            prediction = self.b
            for w in range(len(X[0])):
                prediction.append(X[i][w] * self.w[w])
            predictions.append(prediction)
        return predictions
    def fit(self, X, y):
        self.b = 0
        self.w = [0] * len(X[0])
        for e in range(self.e):
            predictions = self.predict(X)
            