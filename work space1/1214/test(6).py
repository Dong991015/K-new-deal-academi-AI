import numpy as np
black = np.zeros((3, 4), dtype=np.uint8)        # 3*4 칸의 크기를 전부 0칸
ones = np.ones((2, 3), dtype=np.uint8)          # 2*3 칸의 크기를 전부 1칸
gray = np.full((3, 4), 128, dtype=np.uint8)     # 원하는 값으로 채우기
print(black)
print(ones)
print(gray)

