#flip과 rotate로 방향 바꾸기
#거꾸로 달린 카메라는 180도 회전 - 상하반전과는 다른 화면이 된다.
import cv2
img = cv2.imread("data/cctv_day.png")
mirror = cv2.flip(img, 1)                        # 1 : 좌우 반전
upside = cv2.flip(img, 0)                        # 0 : 상하 반전
r180 = cv2.rotate(img, cv2.ROTATE_180)           # 180도 회전
r90 = cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)   # 시계 방향 90도
# r270 = cv2.rotate(img, cv2.ROTATE_90_COUNTERCLOCKWISE)   # 반시계 방향 90도

print(img.shape, mirror.shape, r180.shape, r90.shape)
print("좌우 반전 = [:, ::-1] :", (mirror == img[:, ::-1]).all())
print("180도 = 좌우 + 상하 :", (r180 == cv2.flip(img, -1)).all())
print("180도 = 상하 반전 :", (r180 == upside).all())