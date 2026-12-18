import numpy as np
# np.random.seed(42)                                # 누가 실행해도 같은 난수
noise = np.random.randint(0, 256, size=(3, 5), dtype=np.uint8)
print(noise)                                      # 0 이상 256 미만 정수
# cctv = np.random.randint(90, 111, size=(60, 80), dtype=np.uint8)
# print(cctv.shape, cctv.dtype)                     # 90~110 사이로 흔들리는 회색 바닥
# print(cctv.min(), cctv.max())                     # 90 110
# conf = np.random.rand(4)                          # 0 이상 1 미만 실수 4개
# print(conf.round(2))