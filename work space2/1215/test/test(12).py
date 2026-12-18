# 밝은 픽셀만 표시하기
import numpy as np
import matplotlib.pyplot as plt
np.random.seed(0)
frame = np.random.randint(80, 121, size=(30, 40)).astype(np.uint8)   # 바닥
frame[10:16, 5:9] = 240           # 작업자 안전모
frame[2:8, 28:38] = 250           # 창문 빛
mask = frame >= 200
print("밝은 픽셀:", mask.sum(), "개 / 비율", round(mask.mean() * 100, 1), "%")
only = np.where(mask, frame, 0)   # 밝은 곳은 그대로, 나머지는 검정
plt.imshow(only, cmap="gray", vmin=0, vmax=255)
plt.show()