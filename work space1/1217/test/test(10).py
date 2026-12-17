# putText로 글자 쓰기
# 위치는 글자의 왼쪽아래 - getTextSize로 크기를 재서 배경칸을 먼저 그린다.
# 한글로 쓰면 오류가 생길 수 있음.
import cv2

img = cv2.imread("data/cctv_day.png")
view = img.copy()
text = "DANGER ZONE"                             # 영문으로 쓴다
font = cv2.FONT_HERSHEY_SIMPLEX
scale, thick = 0.5, 1
x, y = 180, 126                                  # 글자의 왼쪽 아래 위치
(tw, th), base = cv2.getTextSize(text, font, scale, thick)   # 글자 크기 재기
print("글자 가로", tw, "세로", th, "아래 여백", base)

cv2.rectangle(view, (x, y - th - 4), (x + tw, y + base), (0, 0, 255), -1)   # 배경 칸
cv2.putText(view, text, (x, y), font, scale, (255, 255, 255), thick)
print("글자 오른쪽 끝:", x + tw, "/ 화면 가로:", img.shape[1])
cv2.imwrite("zone_text.png", view)