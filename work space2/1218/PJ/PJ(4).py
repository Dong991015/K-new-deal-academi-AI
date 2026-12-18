import numpy as np                                                                    # 수치 계산 및 배열 처리를 위해 NumPy를 불러옴
import cv2                                                                          # 영상 처리와 윤곽선 검출을 위해 OpenCV를 불러옴

# 주어진 데이터
img = cv2.imread("data/cctv_noise.png")                                             # 분석할 CCTV 원본 이미지를 파일에서 읽어온다
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)                                          # 색상 범위로 조끼를 쉽게 찾기 위해 BGR을 HSV 색공간으로 변환함
mask = cv2.inRange(hsv, np.array([5, 120, 120]), np.array([20, 255, 255]))          # 주황색 계열 조끼 영역만 흰색(255)으로 남긴 이진 마스크를 만든다
limits = [0, 50, 200, 600]                                                          # 노이즈를 걸러내기 위해 시험해 볼 넓이 기준 목록이다
EXPECTED = 2                                                                        # 원본 사진에서 찾아야 하는 작업자 조끼의 목표 개수다

contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)    # 마스크에서 바깥쪽 윤곽선들만 찾아 전체 영역 목록을 구함

print(f"전체 영역: {len(contours)}")                                                 # 잡음까지 포함한 전체 윤곽선 개수를 출력한다

valid_limits = []                                                                   # 목표 개수(2개)를 만족하는 기준값들을 모아 둘 리스트를 만듦
for limit in limits:                                                                # 미리 정해 둔 면적 기준을 하나씩 꺼내어 검사한다
    passed = [c for c in contours if cv2.contourArea(c) >= limit]                   # 리스트 컴프리헨션으로 기준 넓이 이상인 윤곽선만 걸러냄
    print(f"기준 {limit}: {len(passed)}개")                                          # 각 기준을 통과한 영역의 개수를 출력한다
    if len(passed) == EXPECTED:                                                     # 통과한 개수가 기대한 조끼 수(2개)와 정확히 같다면
        valid_limits.append(limit)                                                  # 후보 기준 목록에 해당 기준값을 추가함

selected_limit = min(valid_limits)                                                  # 조건을 만족하는 기준 중 가장 작은 값을 최종 선택한다
print(f"선택한 기준: {selected_limit}")                                              # 선택된 기준값을 화면에 출력함

selected_contours = [c for c in contours if cv2.contourArea(c) >= selected_limit]   # 선택된 기준을 통과한 최종 조끼 윤곽선들만 다시 추출한다
result_img = img.copy()                                                             # 원본 이미지를 훼손하지 않기 위해 그리기용 복사본을 만듦

for idx, cnt in enumerate(selected_contours, start=1):                              # 1번부터 번호를 매기며 통과한 영역을 하나씩 순회한다
    area = cv2.contourArea(cnt)                                                     # 현재 윤곽선의 실제 넓이를 계산함
    x, y, w, h = cv2.boundingRect(cnt)                                              # 윤곽선을 감싸는 직사각형의 좌상단 좌표와 가로·세로 길이를 구한다
    cx = x + w // 2                                                                 # 사각형 가로 중앙을 기준으로 중심점의 x좌표를 계산함
    cy = y + h // 2                                                                 # 사각형 세로 중앙을 기준으로 중심점의 y좌표를 계산함

    cv2.rectangle(result_img, (x, y), (x + w, y + h), (0, 255, 0), 2)               # 검출된 조끼 영역에 초록색 테두리 사각형을 그림
    cv2.putText(result_img, str(idx), (x, y - 5), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)  # 사각형 위에 영역 번호(1, 2)를 표시한다
    print(f"{idx}번 넓이 {area} 중심 ({cx}, {cy})")                                    # 영역별 번호, 넓이, 중심 좌표를 출력함

cv2.imwrite("vest_boxes.png", result_img)