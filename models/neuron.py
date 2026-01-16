import numpy as np

def sigmoid(x):
    return 1 / (1 + np.exp(-x))

class SimpleNN:
    def __init__(self, input_size, hidden_size=4, output_size=1, lr=0.1, epochs=500):
        self.lr = lr
        self.epochs = epochs
        # bobot untuk input → hidden
        self.W1 = np.random.randn(input_size, hidden_size)
        # bobot untuk hidden → output
        self.W2 = np.random.randn(hidden_size, output_size)

    def train(self, X, y):
        for _ in range(self.epochs):
            # forward
            z1 = np.dot(X, self.W1)
            a1 = sigmoid(z1)
            z2 = np.dot(a1, self.W2)
            a2 = sigmoid(z2)

            # backward
            error = y - a2
            dW2 = np.dot(a1.T, error * a2 * (1 - a2))
            dW1 = np.dot(X.T, np.dot(error * a2 * (1 - a2), self.W2.T) * a1 * (1 - a1))

            # update bobot
            self.W1 += self.lr * dW1
            self.W2 += self.lr * dW2

    def predict(self, inputs):
        z1 = np.dot(inputs, self.W1)
        a1 = sigmoid(z1)
        z2 = np.dot(a1, self.W2)
        a2 = sigmoid(z2)

        if a2 >= 0.7:
            return "Berminyak"
        elif a2 <= 0.3:
            return "Kering"
        else:
            return "Normal"
