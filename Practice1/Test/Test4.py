import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression

def calculateCostFunction(X, theta, Y) -> float:
    m = len(X)
    cost = np.sum((calculateHx(X, theta) - Y)**2) / (2 * m)
    return cost

def calculateHx(X: np.ndarray, theta: np.ndarray) -> np.ndarray:
    hx = np.dot(X, theta)
    return hx

# 1. Đọc dữ liệu
dataFile = pd.read_csv("Advertising.csv")
X = dataFile[['TV', 'radio', 'newspaper']]
Y = dataFile['sales']

# 2. Tạo model và fit
model = LinearRegression()
model.fit(X, Y)

# 3. Xem kết quả
print("Theta / Coefficients:", model.coef_)
print("Bias / Intercept:", model.intercept_)

print(f"Lost function : {calculateCostFunction(X, model.coef_, Y)}")

# 4. Dự đoán
Y_pred = model.predict(X)