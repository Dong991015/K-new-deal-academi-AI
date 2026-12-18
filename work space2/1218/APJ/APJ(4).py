import os
# 폴더를 만들고 저장 경로를 잇기 위해 운영체제 도구를 불러온다
import csv
# 검출 결과를 표 파일로 남기기 위해 CSV 도구를 불러온다
import json
# 구역 설정 파일을 읽고, 사용한 설정을 글자로 남기기 위해 불러온다
import numpy as np
# 색 범위, 커널, 꼭짓점을 OpenCV가 받는 배열로 만들기 위해 불러온다
import cv2
# 사진 읽기, 색 추출, 윤곽선, 도형 그리기를 위해 OpenCV를 불러온다

# 주어진 데이터
FOLDER = os.path.join("safety_note", "day15")
# 표시 사진과 기록 파일을 모아 둘 15일차 폴더 경로다
photos = {"day": "data/cctv_day.png", "noise": "data/cctv_noise.png", "orange": "data/cctv_orange.png"}
# 비교할 사진 3장의 이름과 경로다
SETTINGS = {"lower": [5, 120, 120], "upper": [20, 255, 255],
# 조끼 색 범위 (H, S, V). 숫자만 바꾸면 검출 기준이 같이 바뀐다
            "open": 3, "close": 5, "min_area": 100}
# 열기 칸, 닫기 칸, 이 넓이보다 작은 얼룩은 버리는 기준이다
CONFIG = os.path.join("safety_note", "day14", "zone_config.json")
# 위험구역 다각형 꼭짓점이 저장된 설정 파일이다


def load_polygon(path):
    # 설정 파일에서 위험구역 꼭짓점만 꺼내 오는 함수다
    with open(path, "r", encoding="utf-8") as file:
        # 한글 키가 깨지지 않게 utf-8로 설정 파일을 연다
        config = json.load(file)
        # JSON 글을 딕셔너리로 바꿔 항목을 이름으로 찾게 한다
    return config["polygons"]["위험구역"]
    # 통로가 아니라 위험구역 다각형만 검출 범위로 쓴다


def make_zone_mask(img, polygon):
    # 다각형 안만 흰색인 구역 마스크를 만드는 함수다
    zone = np.zeros(img.shape[:2], dtype=np.uint8)
    # 사진과 같은 크기의 검은 판을 만든다. 검은 칸은 나중에 지워진다
    pts = np.array(polygon, dtype=np.int32)
    # 채우기 함수가 받는 정수 좌표로 꼭짓점을 바꾼다
    cv2.fillPoly(zone, [pts], 255)
    # 다각형 안만 255로 채운다. 이 흰 부분이 위험구역이다
    return zone
    # 조끼 마스크와 겹칠 때 쓸 구역 판을 돌려준다


def clean_mask(img, settings, zone):
    # 조끼 색을 정리하고 구역 밖은 지우는 함수다. 넓이 기준은 여기서 보지 않는다
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    # 주황을 범위로 고르려고 색상·채도·명도가 나뉜 HSV로 바꾼다
    lower = np.array(settings["lower"])
    # 설정 딕셔너리의 하한을 배열로 바꿔 색 범위 함수에 넘긴다
    upper = np.array(settings["upper"])
    # 상한도 같은 이유로 배열로 만든다
    mask = cv2.inRange(hsv, lower, upper)
    # 범위 안 픽셀만 흰색(255), 나머지는 검정(0)으로 남긴다
    open_k = np.ones((settings["open"], settings["open"]), np.uint8)
    # 열기 칸 수는 설정의 open 값(3)을 그대로 쓴다
    close_k = np.ones((settings["close"], settings["close"]), np.uint8)
    # 닫기 칸 수는 설정의 close 값(5)을 그대로 쓴다
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, open_k)
    # 작게 튀는 점 잡음을 깎아 조끼가 아닌 얼룩을 줄인다
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, close_k)
    # 조끼 안 구멍을 메워 한 덩어리가 끊기지 않게 한다
    return cv2.bitwise_and(mask, zone)
    # 구역 마스크와 겹쳐 위험구역 안만 남긴다. 통로 작업자는 여기서 빠진다


def find_regions(mask, min_area):
    # 하얀 덩어리 중 기준 넓이 이상만 박스와 넓이로 고르는 함수다
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    # 안쪽 구멍은 세지 않고 바깥 윤곽만 가져온다. 두 번째 값은 쓰지 않는다
    regions = []
    # (박스, 넓이)를 담을 리스트다. 비어 있으면 나중에 0개로 출력한다
    for contour in contours:
        # 덩어리마다 넓이를 재서 작은 얼룩을 거른다
        area = cv2.contourArea(contour)
        # 윤곽이 감싼 실제 픽셀 넓이다. 가로×세로 칸 수와 다를 수 있다
        if area >= min_area:
            # 설정에서 꺼낸 최소 넓이 이상만 의미 있는 영역으로 남긴다
            x, y, w, h = cv2.boundingRect(contour)
            # 영역을 똑바로 감싸는 사각형의 위치와 가로·세로를 구한다
            regions.append(((x, y, w, h), float(area)))
            # 출력 예처럼 (박스, 510.0) 형태의 소수 넓이로 저장한다
    return regions
    # 기준을 통과한 영역만 돌려준다


def draw_result(img, polygon, regions):
    # 구역 경계, 영역 사각형, 영역 수를 한 장에 그리는 함수다
    view = img.copy()
    # 원본 사진은 그대로 두고 표시는 복사본에만 그린다
    pts = np.array(polygon, dtype=np.int32)
    # 경계선을 그리려면 꼭짓점을 정수 배열로 바꿔야 한다
    cv2.polylines(view, [pts], True, (0, 0, 255), 2)
    # 위험구역 경계를 빨간 선으로 닫아 그린다. True는 끝점과 첫 점을 잇는다
    for box, _area in regions:
        # 통과한 영역마다 초록 사각형을 하나씩 그린다
        x, y, w, h = box
        # (x, y, 가로, 세로)를 풀어 사각형의 두 모서리를 만든다
        cv2.rectangle(view, (x, y), (x + w, y + h), (0, 255, 0), 2)
        # 왼쪽 위와 오른쪽 아래를 잇는 초록 사각형이다
    cv2.putText(view, f"count {len(regions)}", (8, 24), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
    # 한글 글꼴이 없어 영문 count로 영역 수를 왼쪽 위에 적는다
    return view
    # 저장할 표시 사진을 돌려준다


def describe_regions(regions):
    # 개수와 박스 목록을 출력 예 문장으로 만드는 함수다
    if not regions:
        # 하나도 없으면 빈 괄호 없이 0개라고만 보여 준다
        return "0개"
        # 영역이 없는 사진도 0개로 출력하라는 힌트대로다
    return f"{len(regions)}개 {regions}"
    # 예: 1개 [((190, 160, 16, 35), 510.0)]


def build_log_rows(name, regions, settings):
    # 한 사진·한 기준의 결과를 CSV 행으로 만드는 함수다
    used = json.dumps(settings, ensure_ascii=False)
    # 그때 쓴 설정 전체를 글자로 남겨 왜 그런 결과인지 나중에 설명한다
    if not regions:
        # 놓친 경우도 행으로 남겨야 기준을 높여 사라진 이유를 파일에서 볼 수 있다
        return [[name, 0, "-", 0, used]]
        # 번호 0은 검출 없음, 박스 칸은 없음 표시다
    rows = []
    # 영역이 여러 개면 번호 1부터 한 줄씩 나눈다
    for number, (box, area) in enumerate(regions, start=1):
        # 1번부터 번호를 매겨 사진 안 순서를 남긴다
        rows.append([name, number, box, area, used])
        # 사진, 번호, 박스, 넓이, 사용한 설정을 한 행으로 둔다
    return rows
    # 이 기준에서 나온 행만 돌려준다


def save_region_log(path, rows):
    # 모은 행을 region_log.csv로 저장하는 함수다
    with open(path, "w", encoding="utf-8-sig", newline="") as file:
        # 엑셀에서 한글 헤더가 깨지지 않게 utf-8-sig로 새로 쓴다
        writer = csv.writer(file)
        # 리스트 한 줄을 쉼표로 나눠 적는 도구다
        writer.writerow(["사진", "번호", "박스", "넓이", "사용한 설정"])
        # 과제에서 남기라고 한 다섯 항목을 첫 행에 적는다
        writer.writerows(rows)
        # 사진과 기준마다 모은 행을 한 번에 기록한다


polygon = load_polygon(CONFIG)
# 파일에 저장된 꼭짓점으로 구역을 잡아 설정이 바뀌면 검출 범위도 같이 바뀌게 한다
strict = SETTINGS.copy()
# 기본 설정은 그대로 두고 비교용 설정만 복사본에서 고친다
strict["min_area"] = 600
# 최소 넓이를 600으로 올려 작은 작업자 조끼가 빠지는지 비교한다
os.makedirs(FOLDER, exist_ok=True)
# 저장 폴더가 없으면 만들고, 이미 있으면 그 안의 파일을 지우지 않는다
rows = []
# region_log.csv에 넣을 행을 사진마다 여기에 모은다
for name, path in photos.items():
    # day, noise, orange 세 장을 같은 순서로 처리한다
    img = cv2.imread(path)
    # 조끼 색을 보려면 흑백이 아니라 색 있는 사진으로 읽어야 한다
    zone = make_zone_mask(img, polygon)
    # 이 사진 크기에 맞춘 위험구역 마스크를 만든다
    mask = clean_mask(img, SETTINGS, zone)
    # 색 정리와 구역 자르기까지 끝난 마스크다. 넓이 기준은 다음 함수가 적용한다
    base_regions = find_regions(mask, SETTINGS["min_area"])
    # 기본 기준 100으로 영역을 고른다. 값은 딕셔너리에서 꺼내 쓴다
    strict_regions = find_regions(mask, strict["min_area"])
    # 같은 마스크를 기준 600으로 다시 걸러 무엇을 놓치는지 비교한다
    print(f"{name} 기준 {SETTINGS['min_area']} → {describe_regions(base_regions)} / 기준 {strict['min_area']} → {describe_regions(strict_regions)}")
    # 사진마다 두 기준의 개수와 박스를 한 줄로 보여 준다
    cv2.imwrite(os.path.join(FOLDER, f"{name}_regions.png"), draw_result(img, polygon, base_regions))
    # 기본 기준으로 잡은 영역에 빨간 경계, 초록 사각형, 개수를 그려 저장한다
    rows.extend(build_log_rows(name, base_regions, SETTINGS))
    # 기준 100의 결과와 그때 설정을 로그에 추가한다
    rows.extend(build_log_rows(name, strict_regions, strict))
    # 기준 600의 결과도 남겨 놓친 것과 남은 것을 설정값과 함께 설명한다
save_region_log(os.path.join(FOLDER, "region_log.csv"), rows)
# 모은 행을 region_log.csv로 기록한다. 기존 threshold_log.csv는 건드리지 않는다
print(f"저장: {sorted(os.listdir(FOLDER))}")
# 폴더 안 파일 이름을 가나다·알파벳 순으로 보여 무엇을 남겼는지 확인한다
print("(운영 메모) 기준을 600으로 높이면 작업자는 놓치고 설비 덮개만 남는다. 결과와 설정값을 함께 남겨야 왜 잡혔는지, 왜 놓쳤는지 설명할 수 있다.")
# 기준을 올린 문제와, 설정값을 같이 남겨야 하는 이유를 한 줄로 남긴다
