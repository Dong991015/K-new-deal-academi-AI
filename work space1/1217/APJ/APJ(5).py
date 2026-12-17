import os  # 폴더를 만들고 저장 경로를 잇기 위해 운영체제 도구를 불러옴
import csv  # 사진별 픽셀 수와 비율을 표 파일로 남기려고 CSV 도구를 불러옴
import json  # 꼭짓점을 설정 파일로 저장하고 다시 읽으려고 JSON 도구를 불러옴
import numpy as np  # 꼭짓점과 색 범위를 OpenCV가 받는 숫자 배열로 만들려고 넘파이를 불러옴
import cv2  # 사진 읽기, 구역 칠하기, 색 마스크, 글자 그리기에 OpenCV를 불러옴

# 주어진 데이터
FOLDER = os.path.join("safety_note", "day14")  # 설정·로그·결과 사진을 모아 둘 14일차 폴더
USE_MOUSE = False                                      # True : 마우스로 꼭짓점 찍기. False면 아래 points를 그대로 씀
points = [[180, 130], [290, 130], [310, 150], [310, 225], [180, 225]]  # 위험구역 꼭짓점. 좌표 순서는 (x, y)
photos = {"day": "data/cctv_day.png", "orange": "data/cctv_orange.png"}  # 비교할 사진 이름과 파일 경로
LOWER, UPPER = np.array([5, 120, 120]), np.array([20, 255, 255])  # 조끼로 볼 주황의 HSV 하한과 상한
ZONE_NAME = "위험구역"  # 로그와 출력에 쓸 구역 이름. 꼭짓점도 이 이름으로 저장함


def make_folder(folder):  # 결과 폴더가 없으면 만들고, 이미 있으면 그대로 쓰는 함수
    os.makedirs(folder, exist_ok=True)  # day14가 없어도 상위 safety_note까지 한 번에 만듦


def load_previous_config(path):  # 13일차 설정이 있으면 읽어 좌표를 유지하는 함수
    if not os.path.isfile(path):  # 예전 파일이 없으면 새로 만들기만 하면 됨
        return {}  # 빈 설정에서 polygons만 추가할 수 있게 빈 딕셔너리를 돌려줌
    with open(path, "r", encoding="utf-8") as file:  # 한글 구역 이름이 맞게 utf-8로 읽음
        return json.load(file)  # JSON 글자를 딕셔너리로 되돌려 기존 항목을 유지함


def save_zone_config(folder, polygon):  # 기존 설정에 꼭짓점을 더해 day14 파일로 저장하는 함수
    config = load_previous_config("zone_config.json")  # 13일차 좌표를 먼저 읽음. 여기에 항목을 더함
    config["polygons"] = {ZONE_NAME: polygon}  # 사각형 zones는 두고, 다각형 꼭짓점을 polygons로 추가
    path = os.path.join(folder, "zone_config.json")  # 저장 위치는 safety_note/day14/zone_config.json
    with open(path, "w", encoding="utf-8") as file:  # 한글이 깨지지 않게 utf-8로 씀
        json.dump(config, file, ensure_ascii=False, indent=2)  # 한글을 그대로 두고 들여 써서 읽기 쉽게 저장
    return path  # 저장한 파일 경로를 돌려줌


def read_saved_polygon(folder):  # 방금 저장한 설정을 다시 읽어 꼭짓점을 복원하는 함수
    path = os.path.join(folder, "zone_config.json")  # 메모리 값이 아니라 파일에 남은 좌표를 쓰기 위함
    with open(path, "r", encoding="utf-8") as file:  # 저장과 같은 utf-8로 다시 염
        config = json.load(file)  # 파일 내용을 딕셔너리로 되돌림
    return config["polygons"][ZONE_NAME]  # 위험구역 꼭짓점만 꺼내 마스크를 만들게 함


def collect_mouse_points(image_path):  # 창에서 클릭한 점을 원본 좌표로 모으는 함수
    scale = 2  # 320×240은 작아서, 화면만 2배로 키워 클릭하기 쉽게 함
    src = cv2.imread(image_path)  # 클릭 기준이 될 사진을 읽음
    view = cv2.resize(src, None, fx=scale, fy=scale)  # 보여 주는 화면만 확대. 저장 좌표는 원본 기준
    clicked = []  # 찍은 [x, y]를 담는 리스트. 함수 안 리스트라 global이 필요 없음

    def on_mouse(event, x, y, flags, param):  # 마우스가 움직일 때마다 OpenCV가 부르는 함수
        if event != cv2.EVENT_LBUTTONDOWN:  # 왼쪽 버튼을 누른 경우만 점으로 받음
            return  # 이동이나 다른 버튼은 좌표를 바꾸지 않음
        clicked.append([x // scale, y // scale])  # 확대 화면 좌표를 원본 좌표로 나눠 저장
        cv2.circle(view, (x, y), 4, (0, 255, 255), -1)  # 찍힌 점을 노란 점으로 보여 줌. -1은 채우기
        cv2.imshow("points", view)  # 점이 추가된 화면을 다시 그림

    cv2.imshow("points", view)  # 콜백을 연결하기 전에 창 이름을 먼저 만듦
    cv2.setMouseCallback("points", on_mouse)  # 그 창의 클릭을 on_mouse에 연결
    cv2.waitKey(0)  # 점을 다 찍으면 아무 키나 눌러 입력을 끝냄
    cv2.destroyAllWindows()  # 좌표를 받은 뒤 창을 닫음
    return clicked  # 찍은 점 목록을 저장 단계로 돌려줌


def resolve_points(use_mouse, given_points, image_path):  # 마우스 점 또는 주어진 점 중 하나를 고르는 함수
    if use_mouse:  # True일 때만 직접 찍음. 자동 실행에서는 창이 멈추지 않게 False를 씀
        return collect_mouse_points(image_path)  # 클릭으로 모은 원본 좌표를 돌려줌
    return [list(point) for point in given_points]  # 주어진 점을 복사해 원본 리스트가 바뀌지 않게 함


def make_zone_mask(img, polygon):  # 구역 안만 흰색인 마스크를 만드는 함수
    zone = np.zeros(img.shape[:2], dtype=np.uint8)  # 사진과 같은 세로·가로의 검은 마스크. 색 채널은 없음
    pts = np.array(polygon, dtype=np.int32)  # 꼭짓점을 그리기 함수가 받는 정수 배열로 바꿈
    cv2.fillPoly(zone, [pts], 255)  # 다각형 안을 255로 채움. 흰 칸이 위험구역
    return zone  # 비율 계산과 색 남기기에 같은 마스크를 씀


def count_vest_pixels(img, zone, lower, upper):  # 구역 안 조끼 색 픽셀 수와 구역 넓이를 세는 함수
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)  # 색으로 고르려고 BGR을 색상·채도·명도로 바꿈
    vest = cv2.inRange(hsv, lower, upper)  # 세 값이 모두 범위 안이면 255, 아니면 0
    both = cv2.bitwise_and(vest, zone)  # 조끼 색이면서 구역 안인 칸만 남김
    return cv2.countNonZero(both), cv2.countNonZero(zone)  # 조끼 픽셀 수, 구역 픽셀 수를 함께 돌려줌


def calc_color_rate(vest_count, area):  # 구역 넓이로 나눈 조끼 색 비율(%)을 구하는 함수
    if area == 0:  # 점이 없어 구역이 비면 0으로 나눌 수 없음
        return 0.0  # 비율 0으로 끝내 계산이 멈추지 않게 함
    return vest_count / area * 100  # 구역 안 조끼 픽셀 / 구역 넓이 × 100


def draw_marked_zone(img, polygon, rate):  # 반투명 구역, 경계선, 비율 글자가 들어간 사진을 만드는 함수
    pts = np.array(polygon, dtype=np.int32)  # 칠하기와 선 그리기에 같은 정수 꼭짓점을 씀
    overlay = img.copy()  # 원본은 그대로 두고 색은 사본에만 칠함
    cv2.fillPoly(overlay, [pts], (0, 0, 255))  # 구역 안을 빨강으로 채움. 색 순서는 BGR
    view = cv2.addWeighted(overlay, 0.35, img, 0.65, 0)  # 색 35%와 원본 65%를 섞어 안쪽 물체가 비치게 함
    cv2.polylines(view, [pts], True, (0, 0, 255), 2)  # 꼭짓점을 닫아 잇는 빨간 경계선. True는 끝을 처음으로 연결
    text = f"VEST COLOR {rate:.1f}%"  # 힌트의 글자 형식. 비율은 소수 한 자리
    cv2.putText(view, text, (8, 24), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (255, 255, 255), 2, cv2.LINE_AA)  # 왼쪽 위에 흰 글자로 비율을 씀
    return view  # 표시가 끝난 사진을 저장 쪽으로 돌려줌


def keep_zone_colors(img, zone):  # 구역 안 색만 남기고 밖은 검게 만드는 함수
    return cv2.bitwise_and(img, img, mask=zone)  # 마스크가 255인 칸만 원본 색을 남김


def write_color_log(path, rows):  # 사진, 구역, 조끼 픽셀, 비율을 CSV로 기록하는 함수
    with open(path, "w", newline="", encoding="utf-8") as file:  # 한글 헤더가 맞게 utf-8로 씀. newline은 빈 줄을 막음
        writer = csv.writer(file)  # 한 행씩 쉼표로 나눠 쓰는 도구
        writer.writerow(["사진", "구역", "조끼 색 픽셀", "비율"])  # 과제에서 남기라고 한 네 항목을 헤더로 둠
        writer.writerows(rows)  # 사진마다 모은 행을 한 번에 기록


def build_operation_memo(day_rate, orange_rate):  # 비율만 보고 판단하면 생기는 문제를 문장으로 만드는 함수
    if orange_rate > day_rate:  # 작업자가 없는 orange가 더 높으면 색 비율을 착용 증거로 보면 안 됨
        return "[운영 메모] orange 사진의 구역에는 작업자가 없는데 비율이 더 높다. 색 비율은 조끼 착용 증거가 아니라 확인할 장면을 고르는 참고값이다."
    return "[운영 메모] 색 비율은 조끼 착용 증거가 아니라 확인할 장면을 고르는 참고값이다."  # 높낮이가 달라도 색만으로 착용을 확정하지 않음


make_folder(FOLDER)  # 설정과 결과 파일을 쓰기 전에 day14 폴더를 준비
chosen = resolve_points(USE_MOUSE, points, photos["day"])  # 마우스가 꺼져 있으면 주어진 5점을 사용
if len(chosen) < 3:  # 다각형은 꼭짓점이 3개 미만이면 면이 생기지 않음
    print("다각형은 점이 3개 이상 필요합니다.")  # 3개 미만이면 설정 파일을 저장하지 않고 이유를 알림
else:  # 점이 충분할 때만 저장, 마스크, 로그를 진행
    save_zone_config(FOLDER, chosen)  # 13일차 설정에 polygons를 더해 zone_config.json으로 저장
    polygon = read_saved_polygon(FOLDER)  # 저장한 파일을 다시 읽어 그 좌표로 구역을 그림
    rows = []  # CSV에 넣을 사진별 결과 행
    rates = {}  # 사진 이름별 비율. 마지막 운영 메모에서 둘을 비교
    for name, path in photos.items():  # day 다음 orange 순서로 두 사진을 처리
        img = cv2.imread(path)  # 비교할 사진을 색이 있는 상태로 읽음
        zone = make_zone_mask(img, polygon)  # 읽어 온 꼭짓점으로 구역 마스크를 만듦
        vest_count, area = count_vest_pixels(img, zone, LOWER, UPPER)  # 구역 안 조끼 색 픽셀과 구역 넓이를 셈
        rate = calc_color_rate(vest_count, area)  # 넓이로 나눠 사진 크기에 덜 흔들리는 비율을 구함
        rates[name] = rate  # 메모에서 day와 orange를 비교하려고 이름별로 저장
        print(f"{name} 위험구역 조끼 색 {vest_count}픽셀 {rate:.1f}%")  # 이름, 픽셀 수, 소수 한 자리 비율을 출력
        zone_path = os.path.join(FOLDER, f"{name}_zone.png")  # 반투명 구역과 글자가 들어갈 파일 이름
        color_path = os.path.join(FOLDER, f"{name}_color.png")  # 구역 안 색만 남긴 파일 이름
        cv2.imwrite(zone_path, draw_marked_zone(img, polygon, rate))  # 구역, 경계선, 비율 글자를 그려 저장
        cv2.imwrite(color_path, keep_zone_colors(img, zone))  # 구역 밖을 지운 색 추출 결과를 저장
        rows.append([name, ZONE_NAME, vest_count, f"{rate:.1f}"])  # 사진, 구역, 픽셀, 비율을 한 행으로 모음
    write_color_log(os.path.join(FOLDER, "color_log.csv"), rows)  # 모은 행을 color_log.csv에 기록
    print(f"저장: {sorted(os.listdir(FOLDER))}")  # 폴더 안 파일 이름을 정렬해 출력 예와 같은 목록으로 보여 줌
    print(build_operation_memo(rates["day"], rates["orange"]))  # 비율만 비교하면 생기는 문제를 운영 메모로 출력
