# 창으로 보기
import cv2
img = cv2.imread("data/cctv_day.png")
cv2.imshow("CAM-03", img)            # 창 이름은 영문으로
key = cv2.waitKey(0)                 # 0 = 키를 누를 때까지 기다린다
#waitKey(1000) -> 1초후에 자동 종료 (1000 = 1초)
print("누른 키:", chr(key))          # 키 번호 → 글자
cv2.destroyAllWindows()              # 모든 창 닫기