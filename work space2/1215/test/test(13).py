# 컬러 이미지 = 3차원 배열
import numpy as np
import matplotlib.pyplot as plt
img = np.zeros((4, 6, 3), dtype=np.uint8)   # 검은 컬러 캔버스
img[:, 0:2] = [255, 0, 0]                   # 왼쪽 : 빨강 (R, G, B)
img[:, 2:4] = [0, 255, 0]                   # 가운데 : 초록
img[:, 4:6] = [255, 200, 0]                 # 오른쪽 : 노랑(안전 표지)
print(img.shape)          # (4, 6, 3)
print(img[0, 5])          # [255 200   0]  한 픽셀 = 숫자 3개
red = img[:, :, 0]        # 빨강 채널만 → 2차원 흑백 표
print(red.shape, red[0])  # (4, 6) [255 255   0   0 255 255]
plt.imshow(img)           # 컬러는 cmap 없이
plt.show()