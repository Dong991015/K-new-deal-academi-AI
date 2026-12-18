#반전하기(-255에서 빼기)
import numpy as np
import matplotlib.pyplot as plt
frame = np.array([[0, 64, 128, 192, 255]], dtype=np.uint8)
inverted = 255 - frame          # 검정 ↔ 흰색 (uint8 범위를 벗어나지 않는다)
print(frame)
print(inverted)                 # [[255 191 127  63   0]]
sign = np.full((5, 5), 30, dtype=np.uint8)
sign[1:4, 2] = 230              # 어두운 바탕에 밝은 세로 막대
plt.imshow(sign, cmap="gray", vmin=0, vmax=255)
plt.show()
plt.imshow(255 - sign, cmap="gray", vmin=0, vmax=255)   # 밝은 바탕, 어두운 막대
plt.show()