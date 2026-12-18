import numpy as np

floor = np.array([120,121,119,120,122,118])
worker = np.array([120, 30, 240, 121, 50, 235])

for name, arr in [("빈 바닥", floor), ("작업자", worker)]:
    print(f"{name} 표준편차:{round(arr.std(), 1)}")
