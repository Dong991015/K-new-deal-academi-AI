import numpy as np

print(np.array([1,2,3]).dtype)
print(np.array([1.5,2.0]).dtype)
print(np.array([True, False]).dtype)

pixel = np.array([0,128,255], dtype=np.uint8)
print(pixel, pixel.dtype)

conf = np.array([0.92,0.78,0.65])
print((conf * 100).astype(np.int64))

over = np.array([250], dtype=np.uint8)
print(over + 10)