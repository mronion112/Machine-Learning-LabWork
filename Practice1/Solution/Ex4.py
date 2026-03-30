import numpy as np
import pandas as pd 
import matplotlib.pyplot as plt

def read_file(nameFile: str) :
    return pd.read_csv(nameFile)

def getXAndY(dataFile: DataFrame) -> tuple[np.ndarray, np.ndarray]:
    X: np.ndarray = dataFile[['TV', 'radio', 'newspaper']].values
    Y: np.ndarray = dataFile[["sales"]].values

    return X, Y.flatten()

def addBias1(X: np.ndarray) -> np.ndarray:
    X = np.c_[np.ones(X.shape[0]), X]
    return X

def addRandomTheta(X: np.ndarray) -> np.ndarray:
    theta = np.random.rand(X.shape[1])
    return theta

def calculateHx(X: np.ndarray, theta: np.ndarray) -> np.ndarray:
    hx = np.dot(X, theta)
    return hx



def calculateCostFunction(X: np.ndarray, theta: np.ndarray, Y: np.ndarray, lambdaNumber) -> float:
    m = len(X)

    regularizationComponent = lambdaNumber * np.sum(theta**2)
     
    cost = (np.sum((calculateHx(X, theta) - Y.flatten())**2)  + regularizationComponent ) / (2 * m) 

    return cost


def calculateTheta(X: np.ndarray, Y: np.ndarray, theta: np.ndarray, interation: int, learningRate: float, lambdaNumber):
    m = len(X)
    historyE = np.zeros(interation)
    for i in range(interation):
        hx = calculateHx(X, theta)
        gradientE = X.T.dot(hx - Y.flatten()) * (1/m)

        gradientE[1:] += (lambdaNumber / m) * theta[1:]

        theta -=  learningRate*gradientE
        historyE[i] = calculateCostFunction(X, theta, Y, lambdaNumber)
    return theta, historyE



def drawMathLab(historyE):
    plt.plot(range(len(historyE)), historyE, color = 'blue', label='Cost Function')
    plt.xlabel("Interation")
    plt.ylabel("E")
    plt.title("E and Interation")
    plt.grid(True)
    plt.legend()
    plt.show()






if __name__ == "__main__":
    dataFile = read_file("Advertising.csv")

    X: np.ndarray
    Y: np.ndarray
    X, Y = getXAndY(dataFile)

    X = addBias1(X)

    
    theta = addRandomTheta(X)

    print(f"Initial Theta : {theta}")


    # hx = calculateHx(X, theta)

    interation = 10000
    learningRate = 0.000001
    lambdaNumber = 0.01


    theta, historyE = calculateTheta(X, Y, theta, interation, learningRate, lambdaNumber)

    print(f"List final theta : {theta}")
    

    print(f"The final costfunction E = {historyE[-1]}")
    drawMathLab(historyE)
    
    

    