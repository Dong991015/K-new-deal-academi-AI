# 슬라이드 26. 실습 - 잘못된 함수 네 개 고치기 (학생용)
#
# ■ 문제  화면은 뜨지만 결과가 틀리는 함수 네 개의 원인을 찾아 고치고, 고치기 전과 후를 같은 시험으로 비교한다
#
# ■ 사용할 것  (AI에게 요청할 때 이 범위 안에서만 쓰라고 조건을 주세요)
#   - astype, np.clip, copy, 배열 자르기
#   - np.array_equal, shape, is None
#   - 함수, 딕셔너리, if문
#
# ■ 할 일
#   ① bright_bad : 밝게 했는데 밝은 곳이 어두워지는 이유를 찾아 bright_good 만들기
#   ② draw_bad : 원본 사진까지 바뀌는 이유를 찾아 draw_good 만들기
#   ③ crop_bad : 가로와 세로가 바뀐 이유를 찾아 crop_good 만들기
#   ④ empty_bad : 출력이 두 개인 화면에서 사진이 없을 때 실패하는 이유를 찾아 empty_good 만들기
#   ⑤ 시험 네 개를 만들어 고치기 전과 후의 결과를 '틀림 / 맞음'으로 출력
#
# ■ 출력 예
#   밝기: 고치기 전 틀림 → 고친 뒤 맞음
#   그리기: 고치기 전 틀림 → 고친 뒤 맞음
#   자르기: 고치기 전 틀림 → 고친 뒤 맞음
#   빈 입력: 고치기 전 틀림 → 고친 뒤 맞음
#   200 + 100 = 44 (고치기 전) / 255 (고친 뒤)
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

import cv2
import numpy as np

# 주어진 데이터 (잘못된 함수 네 개)
def bright_bad(image, value):                          # 밝기 더하기
    return image + np.uint8(value)

def draw_bad(image):                                   # 구역 그리기
    cv2.rectangle(image, (2, 2), (6, 4), (255, 0, 0), 1)
    return image

def crop_bad(image, x1, y1, x2, y2):                   # 구역만 자르기
    return image[x1:x2, y1:y2]

def empty_bad(image):                                  # 결과 사진과 설명, 두 개를 보여 줄 함수
    if image is None:
        return "사진을 먼저 올려 주세요"
    return image, "완료"

photo = np.full((20, 30, 3), 200, np.uint8)            # 가로 30, 세로 20, 밝기 200

# 여기에 코드를 작성하세요
def bright_good(image, value):                         # ① 밝기를 더하되, 밝은 곳이 어두워지지 않게 고친 함수
    wider = image.astype(np.int16)                     # ① astype으로 계산용 큰 정수로 바꿔, uint8이 255를 넘기면 0부터 다시 세는 일을 막는다
    added = wider + value                              # ① 넓은 칸에서 밝기를 더해, 200+100이 44로 돌아가지 않게 한다
    clipped = np.clip(added, 0, 255)                   # ① np.clip으로 0~255 밖으로 나간 값을 잘라, 사진이 담을 수 있는 밝기 안에 둔다
    return clipped.astype(np.uint8)                    # ① 화면에 보여 줄 수 있게 다시 uint8로 되돌린 사진을 반환한다

def draw_good(image):                                  # ② 구역을 그리되, 원본 사진은 그대로 두는 함수
    marked = image.copy()                              # ② copy로 원본과 다른 사진을 만들어, 사각형을 그려도 원본이 바뀌지 않게 한다
    cv2.rectangle(marked, (2, 2), (6, 4), (255, 0, 0), 1)  # ② 복사본에만 파란 구역을 그려, 결과 사진만 바뀌게 한다
    return marked                                      # ② 그려진 복사본을 돌려주고, 넘겨받은 원본은 건드리지 않는다

def crop_good(image, x1, y1, x2, y2):                  # ③ 가로·세로가 바뀌지 않게 구역만 자르는 함수
    return image[y1:y2, x1:x2]                         # ③ 배열 자르기는 [세로, 가로] 순서라서 y를 먼저, x를 나중에 잘라 가로와 세로가 맞게 한다

def empty_good(image):                                 # ④ 사진이 없어도 결과 사진과 설명, 두 개를 돌려주는 함수
    if image is None:                                  # ④ is None으로 사진이 없는지 먼저 확인해, 없는 사진으로 계산하지 않게 한다
        return None, "사진을 먼저 올려 주세요"          # ④ 화면 출력이 두 개이므로, 사진은 비우고 안내 글을 함께 반환한다
    return image, "완료"                               # ④ 사진이 있으면 결과 사진과 완료 글을 함께 반환한다

def judge_ok(is_ok):                                   # ⑤ 시험 결과 True/False를 출력 예의 '맞음/틀림'으로 바꾸는 함수
    names = {True: "맞음", False: "틀림"}              # ⑤ 딕셔너리로 참이면 맞음, 거짓이면 틀림이 나오게 짝을 지어 둔다
    if is_ok:                                          # ⑤ if문으로 시험이 맞았는지 보고, 딕셔너리에서 알맞은 말을 고른다
        return names[True]                             # ⑤ 시험이 맞으면 '맞음'을 돌려준다
    return names[False]                                # ⑤ 시험이 틀리면 '틀림'을 돌려준다

def check_empty(result):                               # ⑤ 빈 입력의 결과가 사진·설명 두 개인지 확인하는 함수
    first = result[0]                                  # ⑤ 첫 값을 꺼내, 글자면 첫 글자가 오고 두 출력이면 사진 칸이 오게 한다
    if first is None:                                  # ⑤ 첫 값이 None이면 사진 칸을 비운 두 출력이므로 화면이 받을 수 있다
        return True                                    # ⑤ 두 출력이 맞게 왔으면 시험 성공으로 본다
    return False                                       # ⑤ 글자만 오면 첫 값이 None이 아니므로 시험 실패로 본다

bad_bright = bright_bad(photo, 100)                    # ⑤ 고치기 전 함수로 밝기 200에 100을 더해, 밝은 곳이 어떻게 되는지 본다
good_bright = bright_good(photo, 100)                  # ⑤ 고친 함수로 같은 계산을 해, 255에서 멈추는지 본다
want_bright = np.full(photo.shape, 255, np.uint8)      # ⑤ shape로 같은 크기의 사진을 만들고, 200+100은 255로 잘려야 하므로 기대 결과를 둔다
bad_bright_ok = np.array_equal(bad_bright, want_bright)  # ⑤ np.array_equal로 고치기 전 결과가 기대와 같은지 비교한다
good_bright_ok = np.array_equal(good_bright, want_bright)  # ⑤ 고친 뒤 결과가 기대와 같은지 같은 방법으로 비교한다

bad_src = photo.copy()                                 # ⑤ 그리기 시험용으로 사진을 복사해, 원본 photo가 더러워지지 않게 한다
bad_before = bad_src.copy()                            # ⑤ 그리기 전 모습을 남겨, 나중에 원본이 바뀌었는지 비교한다
draw_bad(bad_src)                                      # ⑤ 고치기 전 함수로 구역을 그려, 원본까지 바뀌는지 본다
bad_draw_ok = np.array_equal(bad_src, bad_before)       # ⑤ 그리기 전후가 같으면 원본이 지켜진 것이므로 맞음이다

good_src = photo.copy()                                # ⑤ 고친 함수용으로도 같은 사진을 복사한다
good_before = good_src.copy()                          # ⑤ 그리기 전 모습을 남겨 비교에 쓴다
draw_good(good_src)                                    # ⑤ 고친 함수로 구역을 그려, 원본이 그대로인지 본다
good_draw_ok = np.array_equal(good_src, good_before)   # ⑤ 원본이 그대로면 고친 함수가 맞게 동작한 것이다

bad_crop = crop_bad(photo, 2, 2, 6, 4)                 # ⑤ 고치기 전 함수로 (2,2)~(6,4) 구역을 잘라, 가로·세로가 바뀌는지 본다
good_crop = crop_good(photo, 2, 2, 6, 4)               # ⑤ 고친 함수로 같은 구역을 잘라, 크기가 맞게 나오는지 본다
want_crop = (4 - 2, 6 - 2, photo.shape[2])             # ⑤ 세로는 4-2, 가로는 6-2가 되어야 하므로 기대 shape를 만든다
bad_crop_ok = bad_crop.shape == want_crop              # ⑤ shape로 고치기 전 잘린 사진의 크기가 기대와 같은지 본다
good_crop_ok = good_crop.shape == want_crop            # ⑤ 고친 뒤 잘린 사진의 크기가 기대와 같은지 본다

bad_empty = empty_bad(None)                            # ⑤ 사진을 올리지 않은 것처럼 None을 넣어, 고치기 전 함수가 무엇을 돌려주는지 본다
good_empty = empty_good(None)                          # ⑤ 같은 None을 고친 함수에 넣어, 두 출력이 나오는지 본다
bad_empty_ok = check_empty(bad_empty)                  # ⑤ 고치기 전 결과가 사진·설명 두 개인지 확인한다
good_empty_ok = check_empty(good_empty)                # ⑤ 고친 뒤 결과가 사진·설명 두 개인지 확인한다

print(f"밝기: 고치기 전 {judge_ok(bad_bright_ok)} → 고친 뒤 {judge_ok(good_bright_ok)}")  # ⑤ 밝기 시험의 고치기 전과 후를 출력 예와 같은 한 줄로 보여 준다
print(f"그리기: 고치기 전 {judge_ok(bad_draw_ok)} → 고친 뒤 {judge_ok(good_draw_ok)}")  # ⑤ 그리기 시험의 고치기 전과 후를 같은 형식으로 보여 준다
print(f"자르기: 고치기 전 {judge_ok(bad_crop_ok)} → 고친 뒤 {judge_ok(good_crop_ok)}")  # ⑤ 자르기 시험의 고치기 전과 후를 같은 형식으로 보여 준다
print(f"빈 입력: 고치기 전 {judge_ok(bad_empty_ok)} → 고친 뒤 {judge_ok(good_empty_ok)}")  # ⑤ 빈 입력 시험의 고치기 전과 후를 같은 형식으로 보여 준다
print(f"200 + 100 = {bad_bright[0, 0, 0]} (고치기 전) / {good_bright[0, 0, 0]} (고친 뒤)")  # ⑤ 첫 픽셀 값으로 200+100이 44와 255로 어떻게 다른지 보여 준다

print("===========================================")
# 교수님 정답코드

import cv2
import numpy as np
# 주어진 데이터 (잘못된 함수 네 개)
def bright_bad(image, value):                          # 밝기 더하기
    return image + np.uint8(value)
def draw_bad(image):                                   # 구역 그리기
    cv2.rectangle(image, (2, 2), (6, 4), (255, 0, 0), 1)
    return image
def crop_bad(image, x1, y1, x2, y2):                   # 구역만 자르기
    return image[x1:x2, y1:y2]
def empty_bad(image):                                  # 결과 사진과 설명, 두 개를 보여 줄 함수
    if image is None:
        return "사진을 먼저 올려 주세요"
    return image, "완료"
photo = np.full((20, 30, 3), 200, np.uint8)            # 가로 30, 세로 20, 밝기 200
def bright_good(image, value):
    return np.clip(image.astype(int) + value, 0, 255).astype(np.uint8)   # 넓혀서 더하고 자르기
def draw_good(image):
    view = image.copy()                                # 복사본에 그린다
    cv2.rectangle(view, (2, 2), (6, 4), (255, 0, 0), 1)
    return view

def crop_good(image, x1, y1, x2, y2):
    return image[y1:y2, x1:x2]                         # 세로(y)가 먼저
def empty_good(image):
    if image is None:
        return None, "사진을 먼저 올려 주세요"         # 언제나 두 개를 돌려준다
    return image, "완료"
def test_bright(f):                                    # 더 밝아져야 한다
    return f(photo, 100).mean() > photo.mean()
def test_draw(f):                                      # 원본은 그대로여야 한다
    original = photo.copy()
    f(original)
    return np.array_equal(original, photo)
def test_crop(f):                                      # 가로 10, 세로 5
    return f(photo, 5, 5, 15, 10).shape[:2] == (5, 10)
def test_empty(f):                                     # 값이 두 개여야 한다
    result = f(None)
    return isinstance(result, tuple) and len(result) == 2
tests = {"밝기": (test_bright, bright_bad, bright_good), "그리기": (test_draw, draw_bad, draw_good),
         "자르기": (test_crop, crop_bad, crop_good), "빈 입력": (test_empty, empty_bad, empty_good)}
for name, (test, bad, good) in tests.items():
    before, after = ["맞음" if test(f) else "틀림" for f in (bad, good)]
    print(f"{name}: 고치기 전 {before} → 고친 뒤 {after}")
print("200 + 100 =", bright_bad(photo, 100)[0, 0, 0], "(고치기 전) /", bright_good(photo, 100)[0, 0, 0], "(고친 뒤)")