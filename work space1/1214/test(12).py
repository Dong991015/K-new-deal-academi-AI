import numpy as np
import matplotlib.pyplot as plt

frame = np.full((8, 10), 100, dtype=np.uint8)
frame[2:5, 3:7] = 255
roi = frame[1:6, 2:8]
print(roi.shape)
print(roi)

plt.imshow(frame, cmap="gray", vmin=0, vmax=255)
plt.show()