import numpy as np  # 배열과 좌표 데이터를 다루기 위해 넘파이를 불러옴
import cv2  # 이미지 읽기와 도형·글자 그리기를 위해 OpenCV를 불러옴

# 주어진 데이터
img = cv2.imread("data/cctv_day.png")  # 실습용 CCTV 원본 이미지를 파일에서 읽어옴
points = [[180, 130], [290, 130], [310, 150], [310, 225], [180, 225]]  # 위험구역 다각형의 꼭짓점 (x, y) 좌표 목록을 정의함
RED = (0, 0, 255)  # OpenCV의 BGR 순서에 맞춰 빨간색 튜플을 지정함


def draw_zone(img, points, label, color):  # 위험구역 칠하기, 경계선, 이름 칸을 그리는 함수를 정의함
    pts = np.array(points, dtype=np.int32).reshape((-1, 1, 2))  # cv2.fillPoly와 polylines가 요구하는 정수형 다각형 좌표 형태로 변환함
    overlay = img.copy()  # 원본 이미지를 건드리지 않고 색을 칠한 임시 레이어를 만들기 위해 복사함
    cv2.fillPoly(overlay, [pts], color)  # 지정한 꼭짓점 내부 다각형을 위험구역 색상으로 가득 채움
    out = cv2.addWeighted(img, 0.7, overlay, 0.3, 0)  # 원본 70%, 색칠한 영역 30% 비율로 섞어 반투명 효과를 만듦
    cv2.polylines(out, [pts], isClosed=True, color=color, thickness=2)  # 닫힌 다각형 형태로 두께 2의 위험구역 경계선을 그림[cite: 1]

    x0, y0 = points[0]  # 이름 칸을 배치할 기준점으로 첫 번째 꼭짓점(왼쪽 위 부근) 좌표를 꺼냄[cite: 1]
    font = cv2.FONT_HERSHEY_SIMPLEX  # 관제 화면용 기본 산세리프 글꼴을 선택함
    font_scale = 0.5  # 글자 크기를 화면에 보기 적당한 비율로 설정함
    thickness = 1  # 글자 선 두께를 1로 지정함
    (tw, th), baseline = cv2.getTextSize(label, font, font_scale, thickness)  # 글자 크기에 맞춰 배경 박스 크기를 계산하려고 텍스트 폭과 높이를 구함[cite: 1]

    pad = 4  # 글자가 박스 테두리에 딱 붙지 않도록 여백 픽셀을 설정함
    box_x1 = x0  # 이름 배경 사각형의 왼쪽 x 좌표를 설정함
    box_y2 = y0 - 4  # 이름 배경 사각형의 아래쪽 y 좌표를 경계선 약간 위로 잡음[cite: 1]
    box_y1 = box_y2 - th - baseline - pad * 2  # 글자 높이와 여백을 반영해 이름 배경 사각형의 위쪽 y 좌표를 계산함
    box_x2 = box_x1 + tw + pad * 2  # 글자 너비와 좌우 여백을 더해 이름 배경 사각형의 오른쪽 x 좌표를 계산함

    cv2.rectangle(out, (box_x1, box_y1), (box_x2, box_y2), color, thickness=-1)  # 이름 배경 칸을 칠하기 위해 thickness=-1로 채워진 사각형을 그림[cite: 1]
    text_x = box_x1 + pad  # 배경 칸 안쪽 왼쪽 여백만큼 떨어진 글자 시작 x 좌표를 구함
    text_y = box_y2 - pad - baseline  # 기준선(baseline)을 고려해 글자가 박스 중앙에 오도록 y 좌표를 구함
    cv2.putText(out, label, (text_x, text_y), font, font_scale, (255, 255, 255), thickness, cv2.LINE_AA)  # 이름 칸 위에 흰색 글자로 구역 이름을 부드럽게 출력함[cite: 1]
    return out  # 반투명 영역, 경계선, 이름 칸이 반영된 결과 이미지를 반환함


orig_before = img.copy()  # 함수 실행 전후 원본 이미지가 바뀌지 않았는지 비교하려고 미리 복사해 둠[cite: 1]
result = draw_zone(img, points, "DANGER ZONE", RED)  # 위험구역 표시 함수를 호출해 관제 화면용 결과 이미지를 생성함[cite: 1]

is_original_kept = np.array_equal(img, orig_before)  # 원본 img 배열이 처음과 완전히 동일한지 True/False로 확인함[cite: 1]
print(f"원본 유지: {is_original_kept}")  # 원본 이미지 유지 여부를 출력함[cite: 1]
print(f"구역 안 (225, 180): {img[225, 180]} → {result[225, 180]}")  # 구역 내부 좌표 (y=225, x=180)의 원본 vs 결과 픽셀값 변화를 출력함[cite: 1]
print(f"구역 밖 (100, 50): {img[100, 50]} → {result[100, 50]}")  # 구역 외부 좌표 (y=100, x=50)의 픽셀값이 그대로 유지되는지 출력함[cite: 1]

cv2.imwrite("zone_view.png", result)  # 완성된 관제 화면 이미지를 zone_view.png 파일로 저장함[cite: 1]