import numpy as np
from PIL import Image
import matplotlib.pyplot as plt
img = np.array(Image.open("data/cctv_day.png"))   # 사진 → NumPy 배열
print(type(img))
print(img.shape, img.dtype)       # (240, 320, 3) uint8  세로 240, 가로 320, 컬러
print(img.min(), img.max())
print("안전모 픽셀:", img[112, 70])   # [y, x] = [행, 열] 순서
print("조끼 픽셀:", img[140, 70])
print("왼쪽 위 3×3 빨강 채널:")
print(img[:3, :3, 0])
plt.imshow(img)
plt.show()