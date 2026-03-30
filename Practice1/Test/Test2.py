import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from typing import Tuple

# -------------------------
# Đọc dữ liệu từ CSV
# -------------------------
def read_file(name_file: str) -> pd.DataFrame:
    return pd.read_csv(name_file)

# -------------------------
# Tính cost function (MSE)
# -------------------------
def cost_function(X: np.ndarray, y: np.ndarray, theta: np.ndarray) -> float:
    m = len(y)
    hx = X.dot(theta)                 # Hypothesis
    cost = np.sum((hx - y.flatten())**2) / (2 * m)
    return cost

# -------------------------
# Gradient Descent
# -------------------------
def gradient_descent(
    X: np.ndarray,
    y: np.ndarray,
    theta: np.ndarray,
    alpha: float,
    num_iters: int
) -> Tuple[np.ndarray, np.ndarray]:
    
    m = len(y)
    cost_history = np.zeros(num_iters)
    
    for i in range(num_iters):
        hx = X.dot(theta)
        gradient = (X.T.dot(hx - y.flatten())) / m
        theta -= alpha * gradient
        cost_history[i] = cost_function(X, y, theta)
    
    return theta, cost_history

# -------------------------
# Vẽ cost function
# -------------------------
def plot_cost(cost_history: np.ndarray):
    plt.plot(range(len(cost_history)), cost_history, color='blue')
    plt.xlabel("Iteration")
    plt.ylabel("Cost J")
    plt.title("Cost Function over Iterations")
    plt.grid(True)
    plt.show()

# -------------------------
# Khởi tạo theta ngẫu nhiên
# -------------------------
def random_theta(n: int) -> np.ndarray:
    return np.random.rand(n)  # uniform [0,1)

# -------------------------
# Hàm chính
# -------------------------
if __name__ == "__main__":
    # 1. Đọc dữ liệu
    data = read_file("Advertising.csv")

    # 2. Lấy X và y
    X = data[['TV', 'radio', 'newspaper']].values
    y = data[['sales']].values  # giữ dạng 2D để flatten sau
    
    # 3. Thêm bias
    X = np.c_[np.ones(X.shape[0]), X]
    
    # 4. Khởi tạo theta random
    theta = random_theta(X.shape[1])
    
    # 5. Gradient descent
    alpha = float(input("Your alpha value: "))
    num_iters = 1000
    theta, cost_history = gradient_descent(X, y, theta, alpha, num_iters)
    
    # 6. In kết quả
    print("Theta values after training:", theta)
    print("Final cost:", cost_history[-1])
    
    # 7. Vẽ cost function
    plot_cost(cost_history)