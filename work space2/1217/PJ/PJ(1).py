import numpy as np  # 배열과 숫자 계산을 편하게 하기 위해 NumPy 라이브러리를 가져옴
import cv2  # 이미지 처리와 컴퓨터 비전 기능을 쓰기 위해 OpenCV 라이브러리를 가져옴

# 주어진 데이터
img = cv2.imread("data/cctv_day.png")  # 분석할 CCTV 주간 사진을 불러와 변수에 저장함
vest_box = (60, 120, 80, 170)  # 작업자 1 조끼 영역의 좌표(x1, y1, x2, y2)를 저장함
floor_box = (20, 215, 150, 235)  # 비교용 바닥 영역의 좌표(x1, y1, x2, y2)를 저장함

# 여기에 코드를 작성하세요
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)  # 색상 기준으로 쉽게 찾기 위해 BGR 이미지를 HSV 색 공간으로 변환함
h, s, v = hsv[140, 70]  # 조끼 위 픽셀(x=70, y=140)의 H(색상), S(채도), V(명도) 값을 행[y, x] 순서로 꺼냄
print(f"조끼 H {h} S {s} V {v}")  # 선택한 조끼 픽셀의 H, S, V 값을 출력 예 형식으로 화면에 출력함

lower_vest = np.array([5, 120, 120])  # 조끼 색으로 인정할 H, S, V의 최솟값(하한선) 배열을 만듦
upper_vest = np.array([20, 255, 255])  # 조끼 색으로 인정할 H, S, V의 최댓값(상한선) 배열을 만듦
mask = cv2.inRange(hsv, lower_vest, upper_vest)  # 하한과 상한 범위 안에 들어오는 픽셀만 흰색(255)으로 표시한 마스크를 만듦

vest_pixels = cv2.countNonZero(mask)  # 전체 마스크에서 조끼 색으로 검출된(0이 아닌) 픽셀 개수를 셈
total_pixels = img.shape[0] * img.shape[1]  # 이미지의 세로(높이)와 가로(너비)를 곱해 전체 픽셀 수를 구함
total_ratio = (vest_pixels / total_pixels) * 100  # 전체 픽셀 중 검출된 조끼 픽셀이 차지하는 비율(%)을 계산함
print(f"전체 {vest_pixels}픽셀 ({total_ratio:.2f}%)")  # 전체 검출 픽셀 수와 소수점 둘째 자리까지의 화면 비율을 출력함

vx1, vy1, vx2, vy2 = vest_box  # 조끼 영역 좌표 튜플을 각각의 시작·끝 x, y 값으로 풀어냄
vest_mask = mask[vy1:vy2, vx1:vx2]  # 전체 마스크에서 작업자 1 조끼 영역만 슬라이싱 [y1:y2, x1:x2]으로 잘라냄
vest_area_ratio = (cv2.countNonZero(vest_mask) / vest_mask.size) * 100  # 조끼 박스 안에서 조끼 색이 잡힌 픽셀 비율(%)을 계산함
print(f"조끼 영역 {vest_area_ratio:.0f}%")  # 조끼 영역 검출 비율을 소수점 없이 정수로 출력함

fx1, fy1, fx2, fy2 = floor_box  # 바닥 영역 좌표 튜플을 각각의 시작·끝 x, y 값으로 풀어냄
floor_mask = mask[fy1:fy2, fx1:fx2]  # 전체 마스크에서 바닥 영역만 슬라이싱 [y1:y2, x1:x2]으로 잘라냄
floor_area_ratio = (cv2.countNonZero(floor_mask) / floor_mask.size) * 100  # 바닥 박스 안에서 조끼 색이 잘못 잡힌 픽셀 비율(%)을 계산함
print(f"바닥 영역 {floor_area_ratio:.0f}%")  # 바닥 영역 검출 비율을 소수점 없이 정수로 출력함

vest_only = cv2.bitwise_and(img, img, mask=mask)  # 원본 이미지에서 마스크가 흰색인 부분(조끼 색)만 남기고 나머지는 검게 만듦
cv2.imwrite("vest_only.png", vest_only)  # 조끼 색만 추출된 결과 이미지를 vest_only.png 파일로 저장함