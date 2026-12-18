import numpy as np
import matplotlib.pyplot as plt

img = np.array([[0, 0, 0, 0, 0],
                [0, 255, 255, 255, 0],
                [0, 255, 128, 255, 0],
                [0, 255, 255, 255, 0],
                [0, 0, 0, 0, 0]], dtype=np.uint8)

print(img)
print("크기:", img.shape) #5*5의 튜플형태로 반환

plt.imshow(img, cmap="gray", vmin=0, vmax=255)
plt.show()