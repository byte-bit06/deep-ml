import numpy as np
from sklearn.tree import DecisionTreeClassifier

def train(X_train, y_train, X_val, y_val):
    model = DecisionTreeClassifier()

    model.fit(X_train, y_train)

    def predict(X):
        return model.predict(X)

    return predict