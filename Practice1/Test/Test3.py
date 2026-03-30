import numpy as np
import pandas as pd

# Đọc dữ liệu từ file CSV
data = pd.read_csv("Advertising.csv")

# Tiền xử lý dữ liệu
X = data[['TV', 'radio', 'newspaper']].values  # Các feature
y = data['sales'].values  # Giá trị mục tiêu

# Thêm cột 1 vào X để tính bias
X = np.c_[np.ones(X.shape[0]), X]

# Tính phương trình chuẩn
theta = np.linalg.inv(X.T.dot(X)).dot(X.T).dot(y)

# In các tham số theta
print("Theta values from normal equation:", theta)