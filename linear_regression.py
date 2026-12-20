import numpy as np

X = np.linspace(1, 10, 20)
y = 4*X + 7

m = 0
b = 0
lr = 0.01

for i in range(1000):
    
    guess = m*X + b
    error = np.mean((guess - y)**2) # 1/n * np.sum((mx+b - y)**2)

    dm = 2 * np.mean((guess - y) * X)
    db = 2 * np.mean((guess - y))

    m = m - lr*dm
    b = b - lr*db

print("m:", m)
print("b:", b)