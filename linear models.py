from utilities import flip

class LinearRegression:
    def __init__(self, learn_rate, epochs):
        self.w = []
        self.b = 0
        self.l = learn_rate
        self.e = epochs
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
            errors = []
            for i  in range(X):
                errors.append((predictions[i] - y[i]) * 2)
            bSlope = sum(errors) / len(X)
            wErrors = []
            for i in range(len(X)):
                wError = []
                for w in range(len(X[0])):
                    wError.append(errors[i] * X[i][w])
                wErrors.append(wError)
            wErrors = flip(wErrors)
            wSlopes = []
            for i in range(len(X[0])):
                wSlope = sum(wErrors[i]) / len(X)
                wSlopes.append(wSlope)
            self.b -= bSlope * self.l
            for i in range(self.w):
                self.w[i] -= wSlopes[i] * self.l