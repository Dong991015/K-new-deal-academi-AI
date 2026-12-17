import numpy as np  # 꼭짓점에 배율 배열을 곱하고, 색 범위를 숫자 묶음으로 만들려고 넘파이를 불러옴
import cv2  # 사진 읽기, 크기 변경, 구역 칠하기, 색 마스크, 경계선에 OpenCV를 불러옴

# 주어진 데이터
BASE = (320, 240)                                      # 꼭짓점을 정한 화면 크기. (가로, 세로)라서 사진마다 이 기준으로 배율을 구함
points = [[180, 130], [290, 130], [310, 150], [310, 225], [180, 225]]  # 기준 화면 320×240에서 정한 위험구역 꼭짓점. 좌표는 (x, y)
photos = {"day320": cv2.imread("data/cctv_day.png"),  # 원본 낮 사진. 기준 화면과 같은 320×240
          "day640": cv2.resize(cv2.imread("data/cctv_day.png"), (640, 480)),  # 같은 낮 사진을 2배로 키움. 밝기는 같고 픽셀 수만 다름
          "night480": cv2.resize(cv2.imread("data/cctv_night.png"), (480, 360))}  # 밤 사진을 480×360으로 맞춤. 크기도 밝기도 낮 사진과 다름


def scale_points(points, base, size):  # 기준 화면의 꼭짓점을 지금 사진 크기에 맞게 바꾸는 함수
    base_w, base_h = base  # 꼭짓점을 처음 찍은 가로·세로. 여기서는 320과 240
    photo_w, photo_h = size  # 지금 사진의 가로·세로. 이 크기에 구역이 같은 자리에 오도록 맞춘다
    scale = np.array([photo_w / base_w, photo_h / base_h])  # x 배율, y 배율을 한 배열로 만듦. 예: 640×480이면 둘 다 2
    return (np.array(points) * scale).astype(np.int32)  # 꼭짓점마다 (x, y)에 배율을 곱한 뒤, 그리기 함수가 받는 정수로 바꿈


def calc_zone_ratio(img, polygon, v_low):  # 구역 넓이로 나눈 조끼 색 비율(%)을 구하는 함수. 픽셀 수 그대로는 해상도마다 달라짐
    zone = np.zeros(img.shape[:2], dtype=np.uint8)  # 사진과 같은 크기의 검은 마스크. 구역만 흰색으로 칠하려고 만듦
    cv2.fillPoly(zone, [polygon], 255)  # 배율을 적용한 꼭짓점 안을 255로 채움. 흰 칸 수가 이 사진의 구역 넓이
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)  # 밝기만 바꿔 비교하려고 색을 색상(H)·채도(S)·명도(V)로 바꿈
    lower = np.array([5, 150, v_low], dtype=np.uint8)  # 조끼 주황 하한. 채도(S)는 150으로 고정하고 명도(V)만 120 또는 40
    upper = np.array([20, 255, 255], dtype=np.uint8)  # 조끼 주황 상한. 색상 20까지, 채도와 명도는 최댓값까지 허용
    vest = cv2.inRange(hsv, lower, upper)  # 세 값이 모두 범위 안이면 255, 아니면 0인 조끼 색 마스크
    both = cv2.bitwise_and(vest, zone)  # 조끼 색이면서 구역 안인 칸만 남김. 둘 다 255인 곳만 255가 됨
    area = cv2.countNonZero(zone)  # 구역 넓이. 사진이 커지면 이 값도 커지므로 나눗셈의 분모로 씀
    return cv2.countNonZero(both) / area * 100  # 구역 안 조끼 픽셀 수 / 구역 넓이 × 100 이라서 크기가 달라도 비율로 비교됨


def draw_zone_line(img, polygon):  # 원본 픽셀은 그대로 두고 경계선만 그린 사진을 만드는 함수
    view = img.copy()  # 선 그리기는 배열을 바꾸므로, 저장용 사본에만 그려 원본 비교가 망가지지 않게 함
    cv2.polylines(view, [polygon], True, (0, 0, 255), 2)  # 꼭짓점을 닫아 잇는 빨간 경계선. True는 마지막 점과 첫 점을 연결, 2는 두께
    return view  # 경계선이 들어간 사진을 저장하는 쪽으로 돌려줌


def judge_brightness(ratio_high, ratio_low):  # 명도 하한 120과 40의 비율 차이가 밝기 때문인지 판정하는 함수
    if abs(ratio_high - ratio_low) > 1:  # 절댓값이 1%p보다 크면 같은 구역인데 밝기 기준만 바꿔도 결과가 달라진 것
        return "밝기 영향"  # 밤 사진처럼 어두운 조끼가 높은 명도 기준에서 빠질 때 붙이는 표시
    return "차이 없음"  # 낮 사진처럼 두 비율이 거의 같으면 밝기가 결과를 바꾸지 않은 것


for name, img in photos.items():  # 낮 원본, 키운 낮 사진, 밤 사진을 이름과 함께 하나씩 처리
    height, width = img.shape[:2]  # 배열 크기는 (세로, 가로, 색). 배율과 출력에는 가로·세로가 필요함
    polygon = scale_points(points, BASE, (width, height))  # 320×240 꼭짓점을 이 사진의 가로·세로 배율로 바꿈
    ratio_120 = calc_zone_ratio(img, polygon, 120)  # 낮에 쓰던 명도 하한 120으로 구역 안 조끼 색 비율을 구함
    ratio_40 = calc_zone_ratio(img, polygon, 40)  # 어두운 사진도 잡히게 명도 하한을 40으로 낮춰 같은 구역 비율을 다시 구함
    mark = judge_brightness(ratio_120, ratio_40)  # 두 비율 차이가 1%p를 넘으면 밝기 영향, 아니면 차이 없음
    print(f"{name} {width}×{height} V120 {ratio_120:.1f}% / V40 {ratio_40:.1f}% {mark}")  # 사진 이름, 크기, 두 기준의 비율, 판정을 한 줄로 출력
    cv2.imwrite(f"{name}_zone.png", draw_zone_line(img, polygon))  # 그 사진의 구역 경계선을 그려 이름별 파일로 저장

print("정리: 크기가 다르면 픽셀 수도 달라지므로 구역 넓이로 나눈 비율로 비교한다.")  # 개수 대신 비율을 쓰는 이유를 마지막 한 줄로 출력
