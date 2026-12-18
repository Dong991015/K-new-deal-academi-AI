import numpy as np  # 배열 계산을 위해 NumPy를 불러옴
import cv2  # 영상 처리를 위해 OpenCV를 불러옴

img = cv2.imread("data/cctv_noise.png")  # 윤곽선을 그릴 원본 컬러 이미지를 읽어옴
gray = cv2.imread("data/cctv_noise.png", cv2.IMREAD_GRAYSCALE)  # 밝기만 다루기 위해 흑백으로 읽는다

blur = cv2.medianBlur(gray, 5)  # 점박이 노이즈를 줄이려고 중앙값 블러를 적용함
edges = cv2.Canny(blur, 100, 200)  # 임계값 100과 200으로 경계선만 뽑아낸다
canny_count = int(np.count_nonzero(edges))  # 경계 픽셀(0이 아닌 값) 개수를 세어 정수로 바꿈

_, binary = cv2.threshold(blur, 200, 255, cv2.THRESH_BINARY)  # 200 기준으로 흰색·검정 이진화를 수행한다
contours, _ = cv2.findContours(binary, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)  # 바깥쪽 물체 윤곽선만 찾음

print(f"Canny 경계 픽셀: {canny_count}")  # Canny로 검출된 경계 픽셀 수를 출력함
print(f"윤곽선: {len(contours)} 개")  # 찾아낸 윤곽선(물체) 개수를 출력한다

vis_contours = img.copy()  # 원본을 훼손하지 않으려고 복사본을 만듦
for cnt in contours:  # 윤곽선을 하나씩 순회하며 정보를 계산한다
    area = cv2.contourArea(cnt)  # 윤곽선 내부의 넓이를 구함
    x, y, w, h = cv2.boundingRect(cnt)  # 윤곽선을 감싸는 직사각형 좌표와 크기를 구한다
    print(f"  넓이 {area:.1f} 사각형 ({x}, {y}, {w}, {h})")  # 각 영역의 넓이와 사각형 정보를 출력함
    cv2.rectangle(vis_contours, (x, y), (x + w, y + h), (0, 255, 0), 2)  # 초록색 사각형으로 영역을 표시한다

cv2.drawContours(vis_contours, contours, -1, (0, 0, 255), 2)  # 검출된 윤곽선 자체를 빨간색으로 덧그려 줌

edges_bgr = cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)  # 가로 결합을 위해 흑백 경계 이미지를 3채널로 바꾼다
combined = np.hstack((edges_bgr, vis_contours))  # 왼쪽 Canny, 오른쪽 윤곽선 결과를 나란히 이어 붙임
cv2.imwrite("canny_vs_contours.png", combined)  # 비교 결과를 이미지 파일로 저장한다

print("정리: Canny는 경계의 모양을 보여 주고, 개수·넓이·위치는 윤곽선으로 구한다.")  # 물체 개수·위치 파악 기준을 출력함