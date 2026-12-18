import numpy as np
import matplotlib.pyplot as plt
steps = np.arange(0, 256, 16).reshape(4,4).astype(np.uint8)
print(steps)

plt.imshow(steps, cmap="gray", vmin=0, vmax=255)
plt.title("Steps")
plt.show()

plt.imsave("steps.png", steps, cmap="gray", vmin=0, vmax=255)
print("저장완료")