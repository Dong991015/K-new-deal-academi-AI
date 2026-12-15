#스칼라 연산
import numpy as np
import matplotlib.pyplot as plt

frame = np.array([[40, 50, 60, 70],
[50, 90, 90, 60],
[60, 90, 90, 50],
[70, 60, 50, 40]])       # 어두운 야간 화면 (int64)
brighter = frame + 60      # 모든 칸 +60 : 전체를 밝게
contrast = frame * 2       # 모든 칸 ×2  : 밝은 곳은 더 밝게, 차이가 커진다
print(brighter)
print(contrast)

for img in [frame, brighter, contrast]:
    plt.imshow(img, cmap="gray", vmin=0, vmax=255)
    plt.show()