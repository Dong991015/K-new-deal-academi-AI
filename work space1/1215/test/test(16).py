import numpy as np
import matplotlib.pyplot as plt
a = np.full((3, 4), 50, dtype=np.uint8)      # 처리 전
b = np.full((3, 4), 200, dtype=np.uint8)     # 처리 후
line = np.full((3, 1), 255, dtype=np.uint8)  # 구분선 1열
both = np.hstack([a, line, b])               # 가로로 이어 붙이기 (세로 칸 수가 같아야 한다)
print(both.shape)                            # (3, 9)
print(both)
print(np.vstack([a, b]).shape)               # (6, 4) 세로로 쌓기
plt.imshow(both, cmap="gray", vmin=0, vmax=255)
plt.show()