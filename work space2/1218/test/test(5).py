# 깎기와 부풀리기를 눈으로 보기
# 커널3x3으로 한 칸씩 깎고 부풀린다 OPEN은 점을, CLOSE는 구멍을 없앤다.
import numpy as np
import cv2

def show(name, mask):                            # 마스크를 글자로 그려 본다
    print(name)
    for row in mask:
        print("  " + "".join(["■" if v else "·" for v in row]))

kernel = np.ones((3, 3), np.uint8)               # 3×3 칸을 살펴본다
spot = np.zeros((7, 10), np.uint8)
spot[2:5, 2:5] = 255                             # 물체 3×3
spot[3, 8] = 255                                 # 잡음 점 하나
show("원본 1", spot)
show("깎기 erode", cv2.erode(spot, kernel))
show("깎고 부풀리기 OPEN", cv2.morphologyEx(spot, cv2.MORPH_OPEN, kernel))

hole = np.zeros((7, 10), np.uint8)
hole[2:5, 2:5] = 255
hole[3, 3] = 0                                   # 물체 가운데 구멍
show("원본 2", hole)
show("부풀리기 dilate", cv2.dilate(hole, kernel))
show("부풀리고 깎기 CLOSE", cv2.morphologyEx(hole, cv2.MORPH_CLOSE, kernel))