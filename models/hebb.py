import numpy as np

class HebbModel:
    def __init__(self, input_size):
        # inisialisasi bobot dan bias
        self.weights = np.zeros(input_size)
        self.bias = 0

    def train(self, X, y):
        """
        X : array of inputs (list of lists)
        y : target output (list)
        """
        for i in range(len(X)):
            self.weights += X[i] * y[i]
            self.bias += y[i]

    def predict(self, inputs):
        """
        inputs : list/array dari nilai fitur kulit
        return : label jenis kulit
        """
        result = np.dot(inputs, self.weights) + self.bias
        if result > 0:
            return "Berminyak"
        elif result < -1:
            return "Kering"
        else:
            return "Normal"
