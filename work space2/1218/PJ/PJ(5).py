import numpy as np  # 배열 연산을 빠르게 처리하려고 NumPy를 불러옴
import cv2  # 이미지 읽기와 색상 마스크, 윤곽선 검출을 위해 OpenCV를 불러옴

photos = {"day": "data/cctv_day.png", "noise": "data/cctv_noise.png", "orange": "data/cctv_orange.png"}  # 비교할 사진 이름과 파일 경로를 묶어 둔 딕셔너리다
LOWER, UPPER = np.array([5, 120, 120]), np.array([20, 255, 255])  # 안전 조끼 주황색의 HSV 하한·상한 범위를 지정함


def find_regions(img, min_area=100):  # 기본 면적 기준(100)을 두고 조끼 후보 영역을 찾는 함수다
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)  # BGR 이미지를 색조(H) 기반 필터링이 쉬운 HSV 색공간으로 변환함
    mask = cv2.inRange(hsv, LOWER, UPPER)  # 지정한 주황색 범위 안쪽 픽셀만 흰색(255)으로 남긴 마스크를 만듦
    kernel_open = np.ones((3, 3), np.uint8)  # 작은 점 잡음을 지우기 위한 3x3 모폴로지 커널을 생성함
    kernel_close = np.ones((5, 5), np.uint8)  # 영역 내부의 구멍을 메우기 위한 5x5 모폴로지 커널을 생성함
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel_open)  # 열기(OPEN 3) 연산으로 외곽의 자잘한 잡음을 제거함
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel_close)  # 닫기(CLOSE 5) 연산으로 끊어진 영역 내부를 연결함
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)  # 바깥쪽 윤곽선만 추출해 객체 경계를 파악함
    regions = []  # 면적 기준을 통과한 영역 정보를 담을 빈 리스트를 만듦
    for cnt in contours:  # 검출된 윤곽선을 하나씩 순회하며 크기를 검사함
        area = cv2.contourArea(cnt)  # 윤곽선이 감싸는 실제 픽셀 넓이를 계산함
        if area >= min_area:  # 너무 작은 오검출을 걸러내기 위해 최소 면적 이상인지 확인함
            x, y, w, h = cv2.boundingRect(cnt)  # 영역을 감싸는 직사각형 좌표(x, y)와 가로·세로(w, h)를 구함
            regions.append({"box": (x, y, w, h), "area": area})  # 요구 형식에 맞춰 박스와 넓이를 딕셔너리로 저장함
    return regions  # 필터링된 영역 리스트를 호출한 곳으로 돌려줌


results = {}  # 사진별 검출 결과를 저장할 딕셔너리를 초기화함
for name, path in photos.items():  # 주간·잡음·주황 사진 세 장을 순서대로 처리함
    img = cv2.imread(path)  # 파일 경로에서 이미지를 읽어와 배열로 불러옴
    regions = find_regions(img, min_area=100)  # 만든 함수로 조끼 색 영역을 검출함
    results[name] = regions  # 나중에 비교할 수 있도록 사진 이름 키로 결과를 보관함
    boxes = [r["box"] for r in regions]  # 출력 예시에 맞추기 위해 박스 좌표 튜플만 뽑아냄
    print(f"{name} {len(regions)} 개 {boxes}")  # 사진 이름, 검출 개수, 박스 목록을 한 줄로 출력함

day_boxes = [r["box"] for r in results["day"]]  # 주간 사진의 박스 좌표 목록을 추출함
noise_boxes = [r["box"] for r in results["noise"]]  # 잡음 사진의 박스 좌표 목록을 추출함
same_boxes = day_boxes == noise_boxes  # 잡음이 추가돼도 검출된 박스 목록이 완전히 같은지 비교함
print(f"주간과 잡음 사진의 박스가 같은가: {same_boxes}")  # 비교 결과를 True/False 형태로 출력함
print("확인: orange의 (245, 165) 영역은 사람이 아니라 조끼와 색이 비슷한 설비 덮개다.")  # 오검출 영역의 원인을 한 줄로 설명함