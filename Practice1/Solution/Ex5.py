import numpy as np
import pandas as pd 

def read_file(nameFile: str) :
    return pd.read_csv(nameFile)

def getXAndY(dataFile: DataFrame) -> tuple[np.ndarray, np.ndarray]:
    X: np.ndarray = dataFile[['TV', 'radio', 'newspaper']].values
    Y: np.ndarray = dataFile[["sales"]].values

    return X, Y.flatten()

def addBias1(X: np.ndarray) -> np.ndarray:
    X = np.c_[np.ones(X.shape[0]), X]
    return X

def calculateThetalNormaEquation(X, Y, lambdaNumber):
    I = np.eye(X.shape[1])
    I[0,0] = 0
    X1 = X.T.dot(X) + lambdaNumber*I

    X2 = np.linalg.inv(X1)

    theta = X2.dot(X.T).dot(Y)

    return theta.flatten()

def calculateCostFunction(X: np.ndarray, theta: np.ndarray, Y: np.ndarray) -> float:
    m = len(X)
    cost = np.sum((calculateHx(X, theta) - Y.flatten())**2) / (2 * m)

    return cost

def calculateHx(X: np.ndarray, theta: np.ndarray) -> np.ndarray:
    hx = np.dot(X, theta)
    return hx

if __name__ == "__main__":
    dataFile = read_file("Advertising.csv")

    X: np.ndarray
    Y: np.ndarray
    X, Y = getXAndY(dataFile)

    X = addBias1(X)

    lambdaNumber = 0.001

    theta = calculateThetalNormaEquation(X,Y, lambdaNumber)

    print(theta)

    print(calculateCostFunction(X, theta, Y))

