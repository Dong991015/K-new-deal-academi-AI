import numpy as np  # 배열과 수치 계산을 편하게 처리하려고 넘파이를 불러옴
import cv2  # 이미지 읽기와 마스크 생성, 색상 추출 같은 영상 처리를 위해 OpenCV를 불러옴

img = cv2.imread("data/cctv_day.png")  # 분석할 CCTV 이미지를 파일에서 불러와 변수에 저장함
zones = {"위험구역": [[180, 130], [290, 130], [310, 150], [310, 225], [180, 225]],  # 위험구역 다각형의 꼭짓점 좌표를 딕셔너리로 정의함
         "통로": [[0, 103], [170, 103], [170, 205], [0, 205]]}  # 통로 다각형의 꼭짓점 좌표를 딕셔너리로 정의함


def zone_mask(img, points):  # 이미지 크기와 꼭짓점 목록을 받아 다각형 마스크를 만드는 함수를 정의함
    pts = np.array(points, dtype=np.int32)  # 꼭짓점 좌표를 OpenCV 도형 함수가 요구하는 32비트 정수 배열로 변환함
    mask = np.zeros(img.shape[:2], dtype=np.uint8)  # 이미지의 가로·세로 크기에 맞춰 모든 픽셀이 0(검은색)인 빈 마스크를 만듦
    cv2.fillPoly(mask, [pts], 255)  # 다각형 내부 영역을 255(흰색)로 채워 해당 구역만 선택할 수 있게 함
    return mask  # 완성된 다각형 마스크 배열을 호출한 곳으로 돌려줌


hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)  # BGR 색상을 색조(H), 채도(S), 명도(V)로 분리해 색을 더 쉽게 찾으려고 HSV로 변환함
lower_vest = np.array([15, 100, 100], dtype=np.uint8)  # 안전조끼 색(노랑~주황 계열)의 HSV 최솟값 기준을 지정함
upper_vest = np.array([35, 255, 255], dtype=np.uint8)  # 안전조끼 색(노랑~주황 계열)의 HSV 최댓값 기준을 지정함
vest_mask = cv2.inRange(hsv, lower_vest, upper_vest)  # 지정한 HSV 범위 안에 들어오는 픽셀은 255, 나머지는 0인 조끼 마스크를 만듦

all_zones_mask = np.zeros(img.shape[:2], dtype=np.uint8)  # 두 구역을 합친 전체 구역 마스크를 저장할 빈 배열을 만듦

for name, pts in zones.items():  # 구역 이름과 꼭짓점 좌표를 하나씩 꺼내 구역별 넓이와 조끼 픽셀 비율을 계산함
    z_mask = zone_mask(img, pts)  # 현재 구역의 꼭짓점으로 다각형 마스크를 생성함
    all_zones_mask = cv2.bitwise_or(all_zones_mask, z_mask)  # 나중에 구역 밖 픽셀을 구하려고 전체 구역 마스크에 현재 구역을 누적 합침
    area = cv2.countNonZero(z_mask)  # 구역 마스크에서 0이 아닌(255인) 픽셀 수를 세어 구역의 넓이를 구함
    zone_vest_mask = cv2.bitwise_and(vest_mask, vest_mask, mask=z_mask)  # 조끼 마스크와 현재 구역 마스크를 겹쳐 구역 안의 조끼 영역만 남김
    vest_pixels = cv2.countNonZero(zone_vest_mask)  # 해당 구역 안에 있는 조끼 색 픽셀의 개수를 셈
    ratio = (vest_pixels / area * 100) if area > 0 else 0.0  # 구역 넓이 대비 조끼 색 픽셀이 차지하는 백분율 비율을 계산함
    print(f"{name} 넓이 {area} 조끼 색 {vest_pixels} ({ratio:.1f}%)")  # 출력 예시에 맞춰 구역 넓이, 조끼 픽셀 수, 비율(소수점 첫째 자리)을 출력함

outside_mask = cv2.bitwise_not(all_zones_mask)  # 전체 구역 마스크를 반전시켜 어느 구역에도 속하지 않는 바깥 영역 마스크를 만듦
outside_vest_mask = cv2.bitwise_and(vest_mask, vest_mask, mask=outside_mask)  # 조끼 마스크에서 구역 밖에 해당하는 부분만 남김
outside_vest_pixels = cv2.countNonZero(outside_vest_mask)  # 어느 구역에도 속하지 않는 조끼 색 픽셀 개수를 셈
print(f"구역 밖 조끼 색: {outside_vest_pixels}")  # 구역 밖 조끼 색 픽셀 수를 출력함

zones_only = cv2.bitwise_and(img, img, mask=all_zones_mask)  # 원본 이미지에서 위험구역과 통로 두 곳만 남기고 나머지는 검게 지움
cv2.imwrite("zones_only.png", zones_only)  # 두 구역만 남은 결과 이미지를 zones_only.png 파일로 저장함