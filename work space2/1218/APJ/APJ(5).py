import os                                                                               # 폴더를 만들고 파일 경로를 잇기 위해 운영체제 도구를 불러온다
import csv                                                                              # 비교 결과를 표로 남기기 위해 CSV 도구를 불러온다
import json                                                                             # 구역 꼭짓점이 들어 있는 설정 파일을 읽기 위해 불러온다
import numpy as np                                                                      # 꼭짓점에 배율을 곱하고, 밝기 보정 숫자를 배열로 다루기 위해 불러온다
import cv2                                                                              # 사진 읽기, 구역 칠하기, 조끼 색 찾기를 위해 OpenCV를 불러온다

# 주어진 데이터
FOLDER = os.path.join("safety_note", "day15")                                           # 경계 사진과 비교표를 모아 둘 15일차 폴더다
day = cv2.imread("data/cctv_day.png")                                                   # 기준이 되는 주간 사진이다. 크기는 320×240
night = cv2.imread("data/cctv_night_640.png")                                           # 같은 구도의 야간 사진이다. 크기는 640×480이라 좌표를 키워야 한다
orange = cv2.imread("data/cctv_orange.png")                                             # 작업자 없이 주황 설비만 있는 사진이다. 색만으로 조끼라고 하면 안 되는 예다
LOWER, UPPER = np.array([5, 120, 120]), np.array([20, 255, 255])                        # 조끼 주황의 HSV 하한과 상한이다. 명도 하한이 120이라 어두운 야간은 빠진다
GAIN = 3.0                                                                              # 야간 사진을 3배 밝게 만들 배율이다. 힌트의 보정 식에 이 값을 넣는다
CONFIG = os.path.join("safety_note", "day14", "zone_config.json")                       # 320×240 기준으로 찍어 둔 위험구역 꼭짓점과 base_size가 있는 파일이다


def load_zone_config(path):                                                             # 설정 파일에서 기준 화면 크기와 위험구역 꼭짓점을 꺼내는 함수다
    with open(path, "r", encoding="utf-8") as file:                                     # 한글 구역 이름이 깨지지 않게 utf-8로 설정 파일을 연다
        config = json.load(file)                                                        # JSON 글을 딕셔너리로 바꿔 base_size와 꼭짓점을 이름으로 찾게 한다
    return tuple(config["base_size"]), config["polygons"]["위험구역"]                    # 배율 계산용 (가로, 세로)와, 통로가 아닌 위험구역 꼭짓점만 돌려준다


def scale_polygon(polygon, base_size, image):                                           # 기준 화면의 꼭짓점을 지금 사진 크기의 같은 위치로 옮기는 함수다
    base_w, base_h = base_size                                                          # 꼭짓점을 처음 찍은 가로·세로다. 설정 파일 기준은 320과 240이다
    height, width = image.shape[:2]                                                     # 배열 크기는 (세로, 가로)라서 배율을 곱하기 전에 가로·세로로 다시 꺼낸다
    scale = np.array([width / base_w, height / base_h])                                 # x 배율과 y 배율이다. 640×480이면 둘 다 2라서 같은 구도가 유지된다
    return (np.array(polygon, dtype=np.float64) * scale).astype(np.int32)               # 꼭짓점마다 배율을 곱한 뒤, 그리기 함수가 받는 정수 좌표로 바꾼다


def brighten_image(img, gain):                                                          # 어두운 야간 사진을 배율만큼 밝게 만드는 함수다
    return np.clip(img * gain, 0, 255).astype(np.uint8)                                 # 255를 넘는 값은 255에서 자르고, 사진 형식인 0~255 정수로 되돌린다


def measure_vest_ratio(img, polygon):                                                   # 구역 안 조끼 색 픽셀을 구역 넓이로 나눈 비율(%)을 구하는 함수다
    zone = np.zeros(img.shape[:2], dtype=np.uint8)                                      # 사진과 같은 크기의 검은 판을 만든다. 검은 곳은 구역 밖이라 나중에 빠진다
    cv2.fillPoly(zone, [polygon], 255)                                                  # 배율을 적용한 꼭짓점 안만 흰색으로 채운다. 흰 칸 수가 이 사진의 구역 넓이다
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)                                          # 주황을 범위로 고르려고 색상·채도·명도가 분리된 HSV로 바꾼다
    mask = cv2.inRange(hsv, LOWER, UPPER)                                               # 조끼 색 범위 안만 흰색, 나머지는 검정으로 남긴다
    opened = cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))          # 3칸 OPEN으로 조끼보다 작은 점 잡음을 깎아 없앤다
    inside = cv2.bitwise_and(opened, zone)                                              # 조끼 색이면서 구역 안인 칸만 남긴다. 설비나 통로의 주황은 여기서 빠진다
    return cv2.countNonZero(inside) / cv2.countNonZero(zone) * 100                      # 구역 안 조끼 색 / 구역 넓이 × 100 이라서 320과 640을 비율로 비교할 수 있다


def draw_zone_boundary(img, polygon):                                                   # 원본은 그대로 두고 구역 경계만 그린 사진을 만드는 함수다
    view = img.copy()                                                                   # 선 그리기는 사진을 바꾸므로, 저장용 복사본에만 그려 원본 비율 계산이 섞이지 않게 한다
    cv2.polylines(view, [polygon], True, (0, 0, 255), 2)                                # 꼭짓점을 닫아 잇는 빨간 경계다. True는 끝점과 첫 점을 연결하고 2는 선 두께다
    return view                                                                         # 경계가 표시된 사진을 저장하는 쪽으로 돌려준다


def format_ratio_line(name, img, polygon, ratio):                                       # 사진 이름, 크기, 첫 꼭짓점, 조끼 색 비율을 한 줄 문장으로 만드는 함수다
    height, width = img.shape[:2]                                                       # 출력 예는 가로×세로 순서라서 배열의 세로·가로를 그 순서로 꺼낸다
    first = [int(polygon[0][0]), int(polygon[0][1])]                                    # 첫 꼭짓점을 일반 정수 목록으로 바꿔 [180, 130]처럼 쉼표가 보이게 한다
    return f"{name} {width}×{height} 첫 꼭짓점 {first} 조끼 색 {ratio:.1f}%"             # 소수 한 자리로 맞춰 출력 예와 같은 한 줄을 만든다


def judge_correction(day_ratio, fixed_ratio):                                           # 보정한 야간이 주간과 가까운지 판정하는 함수다
    gap = abs(fixed_ratio - day_ratio)                                                  # 두 비율의 차이(%p)다. 부호는 필요 없고 거리만 보면 된다
    label = "주간과 비슷" if gap <= 0.5 else "확인 필요"                                  # 차이가 0.5%p 안이면 비슷하다고 보고, 그보다 크면 다시 확인한다
    return gap, label                                                                   # 출력 문장에 쓸 차이와 판정 단어를 함께 돌려준다


def build_admin_report(night_ratio, fixed_ratio, day_ratio, orange_ratio, label):       # 관리자에게 보여줄 두 줄 보고를 만드는 함수다
    if label == "주간과 비슷":                                                           # 보정 결과가 주간에 가까울 때만 비슷해졌다는 문장을 쓴다
        first = f"야간은 보정 전 {night_ratio:.1f}%에서 보정 후 {fixed_ratio:.1f}%로 주간({day_ratio:.1f}%)과 비슷해졌습니다. 야간 화면은 밝기 보정이 필요합니다."  # 0%는 조끼가 없다는 뜻이 아니라 어두워서 안 보인 것임을 밝힌다
    else:                                                                               # 0.5%p보다 차이가 크면 비슷하다고 말하지 않고 확인을 요청한다
        first = f"야간은 보정 전 {night_ratio:.1f}%에서 보정 후 {fixed_ratio:.1f}%입니다. 주간({day_ratio:.1f}%)과 차이가 커서 확인이 필요합니다."  # 보정해도 주간과 다르면 그 차이를 그대로 보고한다
    second = f"작업자가 없는 사진도 {orange_ratio:.1f}%로 나왔습니다. 주황색 설비 때문이므로 색 비율만으로 조끼 착용을 확정할 수 없습니다."  # 사람이 없어도 주황 설비가 비율을 올리므로 색만으로 착용을 확정할 수 없다
    return first, second                                                                # 보고서의 두 줄을 순서대로 돌려준다


def save_compare_log(path, rows):                                                       # 사진별 크기, 첫 꼭짓점, 비율을 compare_log.csv로 남기는 함수다
    with open(path, "w", encoding="utf-8-sig", newline="") as file:                     # 엑셀에서 한글 제목이 깨지지 않게 utf-8-sig로 새로 쓴다
        writer = csv.writer(file)                                                       # 리스트 한 줄을 쉼표로 나눠 적는 도구다
        writer.writerow(["사진", "가로", "세로", "첫꼭짓점", "조끼색비율"])                # 나중에 왜 그 비율이 나왔는지 보도록 비교에 쓴 항목을 첫 행에 적는다
        writer.writerows(rows)                                                          # 네 사진의 결과 행을 한 번에 기록한다


base_size, polygon = load_zone_config(CONFIG)                                           # 파일의 기준 크기와 꼭짓점을 읽어 사진마다 같은 구역을 쓰게 한다
night_fixed = brighten_image(night, GAIN)                                               # 야간만 3배 밝힌다. 보정 전 사진과 나란히 비교하려고 새 사진으로 둔다
photos = [("day", day), ("night", night), ("night_fixed", night_fixed), ("orange", orange)]  # 이름과 사진을 출력 순서대로 묶는다. 보정 전 야간이 0%여도 조끼가 없다는 뜻은 아니다
os.makedirs(FOLDER, exist_ok=True)                                                      # 저장 폴더가 없으면 만들고, 이미 있으면 그 안의 파일을 지우지 않는다
rows = []                                                                               # compare_log.csv에 넣을 행을 사진마다 여기에 모은다
ratios = {}                                                                             # 판정과 보고에 쓸 비율을 사진 이름으로 다시 찾기 위한 딕셔너리다
for name, img in photos:                                                                # 주간, 야간, 보정한 야간, 주황 설비 사진을 같은 방식으로 처리한다
    scaled = scale_polygon(polygon, base_size, img)                                     # 320 기준 꼭짓점을 이 사진의 가로·세로 배율로 옮겨 같은 구역이 되게 한다
    ratio = measure_vest_ratio(img, scaled)                                             # OPEN으로 잡음을 지운 뒤 구역 안 조끼 색 비율을 구한다
    ratios[name] = ratio                                                                # 주간과 보정 야간을 나중에 빼려고 이름과 함께 기억한다
    print(format_ratio_line(name, img, scaled, ratio))                                  # 크기, 첫 꼭짓점, 비율을 출력 예와 같은 한 줄로 보여 준다
    cv2.imwrite(os.path.join(FOLDER, f"{name}_compare.png"), draw_zone_boundary(img, scaled))  # 그 사진의 구역 경계를 빨간 선으로 그려 저장한다
    height, width = img.shape[:2]                                                       # 표에는 화면 크기를 가로·세로 숫자로 남긴다
    first = [int(scaled[0][0]), int(scaled[0][1])]                                      # 640 화면은 첫 점이 [360, 260]처럼 두 배가 됐는지 표에서도 확인한다
    rows.append([name, width, height, first, f"{ratio:.1f}"])                           # 사진 한 장의 비교 기록을 소수 한 자리 비율로 한 행에 담는다
gap, label = judge_correction(ratios["day"], ratios["night_fixed"])                     # 보정 후 비율이 주간과 0.5%p 안인지 판정한다
print(f"보정 결과: {label} (차이 {gap:.1f}%p)")                                          # 판정 단어와 차이(%p)를 한 줄로 보여 준다
save_compare_log(os.path.join(FOLDER, "compare_log.csv"), rows)                         # 네 장의 크기·꼭짓점·비율을 compare_log.csv로 남긴다
report_night, report_orange = build_admin_report(ratios["night"], ratios["night_fixed"], ratios["day"], ratios["orange"], label)  # 밝기 보정이 필요한 이유와, 색만으로 확정할 수 없는 이유를 두 줄로 만든다
print("[관리자 보고]")                                                                    # 이 아래 두 줄이 관리자에게 전달할 보고임을 표시한다
print(report_night)                                                                     # 야간 0%는 미착용이 아니라 어두워서 안 보인 것이므로 밝기 보정이 필요하다고 알린다
print(report_orange)                                                                    # 작업자가 없는 사진도 비율이 나오므로 색 비율만으로 조끼 착용을 확정할 수 없다고 알린다
