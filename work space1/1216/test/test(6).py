#박스 좌표로 구역 자르기
import cv2

img = cv2.imread("data/cctv_day.png")
box = (180, 130, 310, 225)           # 위험구역 (x1, y1, x2, y2)
x1, y1, x2, y2 = box
roi = img[y1:y2, x1:x2]              # 세로 먼저, 가로 나중
print("ROI:", roi.shape)

def crop(image, box):                # 화면 안으로 맞춘 뒤 자르기
    h, w = image.shape[:2]
    x1, y1, x2, y2 = box
    x1, y1 = max(0, x1), max(0, y1)
    x2, y2 = min(w, x2), min(h, y2)
    return image[y1:y2, x1:x2].copy()

print("왼쪽 밖:", img[10:50, -20:30].shape)           # 그냥 자르면 빈 조각
print("crop 사용:", crop(img, (-20, 10, 30, 50)).shape)
print("오른쪽 밖:", crop(img, (280, 200, 400, 300)).shape)