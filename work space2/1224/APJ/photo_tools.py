# 슬라이드 27. 종합 실습 - ① 사진 처리 함수 모음 (학생용)
#
# ■ 문제  화면 코드 없이 사진만 다루는 함수를 한 파일에 모으고, 다른 파일에서 불러 쓸 수 있게 만든다
#
# ■ 사용할 것  (AI에게 요청할 때 이 범위 안에서만 쓰라고 조건을 주세요)
#   - cv2.imread, cvtColor, rectangle, np.clip
#   - json.load, 딕셔너리, 함수, None
#   - if __name__ == '__main__'
#
# ■ 할 일
#   ① read_photo(path) : RGB 사진 반환, 파일이 없으면 None
#   ② adjust(image, brightness, contrast) : 대비를 곱하고 밝기를 더한 뒤 0~255로 자르기
#   ③ load_zones(path) : 구역 좌표와 기준 크기 읽기
#   ④ fit_zone(box, base, image) : 사진 크기에 맞게 좌표 늘리거나 줄이기
#   ⑤ draw_zone(image, box) : 복사본에 구역을 그린 사진과 잘라 낸 사진 반환
#   ⑥ 시험 코드는 파일을 직접 실행할 때만 동작하게 하기
#
# ■ 출력 예
#   data/cctv_night.png → 구역 (180, 130, 310, 225) 크기 130 x 95
#     밝기 45 → 110 / 원본 그대로: True
#   data/cctv_night_640.png → 구역 (360, 260, 620, 450) 크기 260 x 190
#     밝기 45 → 110 / 원본 그대로: True
#   data/none.png → 사진이 없습니다
#
# ■ 힌트  (막히면 하나씩 보세요)
#   • cv2.imread는 파일이 없으면 None을 준다
#   • 늘어난 배수 : 사진 가로 / 기준 가로
#   • 선 두께도 사진 크기에 맞춘다 : max(2, 가로 // 160)
#   • 화면 파일에서는 from photo_tools import adjust
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

import json
import cv2
import numpy as np

# 주어진 데이터 (구역 설정 파일과 시험할 사진)
CONFIG = "data/zone_config.json"
PHOTOS = ["data/cctv_night.png", "data/cctv_night_640.png", "data/none.png"]

# 여기에 코드를 작성하세요
def read_photo(path):                                  # ① 파일 경로를 받아 RGB 사진을 돌려주고, 없으면 None을 주는 함수
    bgr = cv2.imread(path)                             # ① cv2.imread로 사진을 읽는다. 파일이 없으면 힌트처럼 None이 온다
    if bgr is None:                                    # ① None인지 먼저 확인해, 없는 사진에 색 변환을 하지 않게 한다
        return None                                    # ① 사진이 없으면 호출한 쪽이 안내 글을 낼 수 있게 None을 그대로 돌려준다
    return cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)        # ① OpenCV는 BGR로 읽으므로 cvtColor로 화면과 같은 RGB로 바꿔 반환한다

def adjust(image, brightness, contrast):               # ② 대비를 곱하고 밝기를 더한 뒤 0~255로 자른 사진을 돌려주는 함수
    wider = image.astype(np.float32)                   # ② 계산 전에 넓은 실수로 바꿔, uint8이 255를 넘기면 0부터 다시 세는 일을 막는다
    changed = wider * contrast + brightness            # ② 대비를 먼저 곱하고 밝기를 더해, 문제에서 말한 보정 순서를 지킨다
    clipped = np.clip(changed, 0, 255)                 # ② np.clip으로 0보다 작거나 255보다 큰 값을 잘라, 사진이 담을 수 있는 범위에 둔다
    return clipped.astype(np.uint8)                    # ② 화면에 보여 줄 수 있게 다시 0~255 정수 사진으로 바꿔 반환한다

def load_zones(path):                                  # ③ 설정 파일에서 구역 좌표와 기준 크기를 읽어 오는 함수
    with open(path, encoding="utf-8") as file:         # ③ 한글 구역 이름이 깨지지 않게 utf-8로 설정 파일을 연다
        config = json.load(file)                       # ③ json.load로 글자를 딕셔너리로 바꿔, 이름표로 값을 꺼낼 수 있게 한다
    return config["zones"], config["base_size"]        # ③ 구역 좌표 딕셔너리와 기준 가로·세로를 함께 돌려, 다음 함수가 쓰게 한다

def fit_zone(box, base, image):                        # ④ 기준 화면의 구역 좌표를 지금 사진 크기에 맞게 늘리거나 줄이는 함수
    base_w, base_h = base                              # ④ 좌표를 처음 잰 기준 가로와 세로를 꺼낸다
    height, width = image.shape[:2]                    # ④ 사진 크기는 (세로, 가로)라서 배율 계산용으로 가로·세로를 다시 읽는다
    scale_x = width / base_w                           # ④ 힌트처럼 사진 가로를 기준 가로로 나눠, 가로가 몇 배인지 구한다
    scale_y = height / base_h                          # ④ 세로도 같은 방법으로 나눠, 사진이 커지거나 작아져도 같은 위치를 가리키게 한다
    x1, y1, x2, y2 = box                               # ④ 왼쪽, 위, 오른쪽, 아래 좌표를 나눠 각각에 배율을 곱할 수 있게 한다
    return (int(x1 * scale_x), int(y1 * scale_y), int(x2 * scale_x), int(y2 * scale_y))  # ④ 픽셀 위치는 정수여야 하므로 배율을 곱한 뒤 정수 좌표로 반환한다

def draw_zone(image, box):                             # ⑤ 원본은 두고, 구역을 그린 사진과 잘라 낸 사진을 함께 돌려주는 함수
    marked = image.copy()                              # ⑤ copy로 원본과 다른 사진을 만들어, 사각형을 그려도 원본이 바뀌지 않게 한다
    x1, y1, x2, y2 = box                               # ⑤ 그릴 사각형의 두 모서리를 꺼낸다
    thickness = max(2, image.shape[1] // 160)          # ⑤ 힌트처럼 선 두께를 사진 가로에 맞춰, 큰 사진에서도 선이 너무 가늘지 않게 한다
    cv2.rectangle(marked, (x1, y1), (x2, y2), (255, 0, 0), thickness)  # ⑤ 복사본에만 빨간 테두리를 그려, 관심 구역을 눈에 보이게 한다
    cropped = image[y1:y2, x1:x2]                      # ⑤ 배열 자르기는 [세로, 가로]라서 위:아래, 왼쪽:오른쪽으로 구역 안만 잘라 낸다
    return marked, cropped                             # ⑤ 구역을 그린 사진과 잘라 낸 사진을 함께 반환한다

if __name__ == '__main__':                             # ⑥ 이 파일을 직접 실행할 때만 아래 시험을 하고, 다른 파일에서 불러올 때는 실행하지 않는다
    zones, base = load_zones(CONFIG)                   # ⑥ 주어진 설정 파일에서 구역 좌표와 기준 크기를 읽는다
    danger = zones["위험구역"]                          # ⑥ 출력 예에 나온 위험구역 좌표만 꺼내, 사진마다 같은 구역을 쓰게 한다
    for path in PHOTOS:                                # ⑥ 주어진 사진 세 장을 하나씩 꺼내 같은 순서로 시험한다
        photo = read_photo(path)                       # ⑥ 사진을 RGB로 읽고, 파일이 없으면 None을 받는다
        if photo is None:                              # ⑥ 사진이 없으면 구역을 그리거나 밝기를 재지 않고 안내만 한다
            print(f"{path} → 사진이 없습니다")          # ⑥ 출력 예와 같이 없는 파일 이름과 안내 글을 보여 준다
            continue                                   # ⑥ 다음 사진으로 넘어가, 없는 사진 때문에 시험이 멈추지 않게 한다
        box = fit_zone(danger, base, photo)            # ⑥ 기준 좌표를 지금 사진 크기에 맞게 늘리거나 줄인다
        before = photo.copy()                          # ⑥ 그리기 전 원본을 남겨, 나중에 원본이 그대로인지 비교한다
        marked, cropped = draw_zone(photo, box)        # ⑥ 복사본에 구역을 그리고, 구역 안 사진도 함께 받는다
        x1, y1, x2, y2 = box                           # ⑥ 늘리거나 줄인 좌표로 구역 가로·세로를 구한다
        width, height = x2 - x1, y2 - y1               # ⑥ 오른쪽-왼쪽, 아래-위로 출력 예에 넣을 구역 크기를 구한다
        bright = adjust(photo, 20, 2)                  # ⑥ 대비 2를 곱하고 밝기 20을 더해, 출력 예의 45 → 110이 나오게 한다
        same = np.array_equal(photo, before)           # ⑥ 그리기 뒤에도 원본 사진이 그대로인지 True/False로 확인한다
        print(f"{path} → 구역 {box} 크기 {width} x {height}")  # ⑥ 파일 이름, 구역 좌표, 크기를 출력 예와 같은 첫 줄로 보여 준다
        print(f"  밝기 {photo.mean():.0f} → {bright.mean():.0f} / 원본 그대로: {same}")  # ⑥ 밝기 변화와 원본 유지 여부를 출력 예와 같은 둘째 줄로 보여 준다
