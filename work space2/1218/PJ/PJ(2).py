import numpy as np  # 배열과 행렬 연산을 편하게 쓰기 위해 넘파이를 불러옴
import cv2  # 영상 처리와 모폴로지 연산을 수행하기 위해 OpenCV를 불러옴

# 주어진 데이터
img = cv2.imread("data/cctv_noise.png")  # CCTV 원본 이미지를 파일에서 읽어와 변수에 저장한다
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)  # 색상 범위로 대상을 찾기 쉽게 BGR 이미지를 HSV 색 공간으로 변환함
mask = cv2.inRange(hsv, np.array([5, 120, 120]), np.array([20, 255, 255]))  # 주황 계열 색 범위에 해당하는 영역만 흰색(255) 마스크로 추출한다
vests = [(60, 120, 80, 170), (190, 160, 206, 195)]  # 조끼 두 벌의 좌표(x1, y1, x2, y2)를 리스트로 정의함


def score(m):  # 마스크에서 조끼 안 픽셀 수와 조끼 밖 잡음 픽셀 수를 계산하는 함수를 정의한다
    inside = sum(cv2.countNonZero(m[y1:y2, x1:x2]) for x1, y1, x2, y2 in vests)  # 각 조끼 영역을 잘라내어 흰색 픽셀(0이 아닌 값) 개수를 모두 더함
    outside = cv2.countNonZero(m) - inside  # 전체 흰색 픽셀 수에서 조끼 안 픽셀 수를 빼서 조끼 밖 잡음 개수를 구한다
    return inside, outside  # 계산된 (조끼 안 픽셀 수, 조끼 밖 잡음 픽셀 수) 튜플을 반환함


def make_kernel(k):  # 지정한 크기 k의 정사각형 구조 요소(커널)를 만드는 도우미 함수다
    return np.ones((k, k), np.uint8)  # 모폴로지 연산에 사용할 k×k 크기의 1로 채워진 uint8 배열을 생성함


def open_op(m, k):  # 작은 점 잡음을 없애는 열기(OPEN, 침식 후 팽창) 연산을 수행하는 함수다
    return cv2.morphologyEx(m, cv2.MORPH_OPEN, make_kernel(k))  # 크기 k 커널로 MORPH_OPEN 연산을 적용해 외곽의 잔여 잡음을 제거함


def close_op(m, k):  # 대상 내부의 구멍을 메우는 닫기(CLOSE, 팽창 후 침식) 연산을 수행하는 함수다
    return cv2.morphologyEx(m, cv2.MORPH_CLOSE, make_kernel(k))  # 크기 k 커널로 MORPH_CLOSE 연산을 적용해 조끼 안의 빈 구멍을 채운다


print(f"원래 마스크: {score(mask)}")  # 원본 마스크 상태에서 조끼 안과 밖의 픽셀 점수를 출력함
print(f"OPEN 3: {score(open_op(mask, 3))}")  # 커널 크기 3으로 열기 연산을 한 뒤 점수를 출력해 작은 잡음 제거 효과를 확인한다
print(f"OPEN 9: {score(open_op(mask, 9))}")  # 커널 크기 9로 열기 연산을 한 뒤 점수를 출력해 조끼가 깎이기 시작하는지 본다
print(f"OPEN 17: {score(open_op(mask, 17))}")  # 커널 크기 17로 열기 연산을 한 뒤 점수를 출력해 커널이 너무 클 때 조끼가 사라지는 현상을 확인함

close5_only = close_op(mask, 5)  # 원본 마스크에 크기 5 닫기 연산만 적용해 구멍은 메우되 밖 잡음이 남는지 확인한다
print(f"CLOSE 5만: {score(close5_only)}")  # 닫기 연산만 단독으로 썼을 때의 조끼 안·밖 픽셀 수를 출력함

best_mask = close_op(open_op(mask, 3), 5)  # 먼저 OPEN 3으로 바깥 잡음을 지운 뒤 CLOSE 5로 안쪽 구멍을 메워 최적 마스크를 만든다
print(f"OPEN 3 → CLOSE 5: {score(best_mask)}")  # 순서대로 조합한 마스크가 잡음 0에 조끼 1560을 잘 보존하는지 출력함

cv2.imwrite("clean_mask.png", best_mask)  # 가장 좋은 결과인 정제된 마스크를 clean_mask.png 파일로 저장한다
print("정리: 커널이 크면 구멍 난 조끼부터 깎이고, 조끼 폭(16칸)을 넘으면 모두 사라진다.")  # 실습 결과를 한 줄로 요약해 출력함