#imwrite() 함수로 저장하기 -> 확장자가 저장 형식을 정한다.(확장자를 잘 정해야함).
import os
import cv2

img = cv2.imread("data/cctv_day.png")
os.makedirs("snapshots", exist_ok=True)

print(cv2.imwrite("snapshots/cam03.png", img))   # PNG : 값이 그대로 남는다
print(cv2.imwrite("snapshots/cam03.jpg", img))   # JPG : 작지만 값이 조금 변한다

for name in ["cam03.png", "cam03.jpg"]:
    path = os.path.join("snapshots", name)
    back = cv2.imread(path)                      # 저장한 파일을 다시 읽기
    size = os.path.getsize(path) // 1024         # 바이트 → KB
    print(name, size, "KB / 원본과 같은가", (back == img).all())