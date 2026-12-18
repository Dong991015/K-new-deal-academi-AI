import numpy as np                                                                          # 색 범위와 모폴로지 커널을 배열로 만들기 위해 불러온다
import cv2                                                                                  # 사진 읽기, 블러, 색 추출, 윤곽선을 위해 OpenCV를 불러온다

# 주어진 데이터
img = cv2.imread("data/cctv_noise.png")                                                     # 점 잡음이 섞인 CCTV 사진을 색 그대로 읽는다
vests = [(60, 120, 80, 170), (190, 160, 206, 195)]                                         # 조끼 두 벌의 칸 (x1, y1, x2, y2). 채움 비율의 분모가 된다
methods = {"그대로": [], "블러만": ["median"], "OPEN만": ["open"],                          # 같은 기준으로 비교할 네 가지 방법과 각 방법의 단계 이름
           "OPEN+CLOSE": ["open", "close"]}                                                # 단계 목록이 짧을수록 단순한 방법이다
LOWER, UPPER = np.array([5, 120, 120]), np.array([20, 255, 255])                           # 안전 조끼 주황의 HSV 하한과 상한이다


def make_mask(img, steps):                                                                  # 단계 목록대로 조끼 마스크를 만든다. 이름과 인자는 문제에 정해져 있다
    photo = img.copy()                                                                      # 원본 사진을 바꾸지 않으려고 복사본에서 작업한다
    if "median" in steps:                                                                   # 블러는 색을 뽑기 전 사진에 건다. 점 잡음을 먼저 눌러야 주황 얼룩이 줄어든다
        photo = cv2.medianBlur(photo, 5)                                                    # 5칸 안의 가운데 값으로 바꿔 소금·후추처럼 튀는 점을 지운다
    hsv = cv2.cvtColor(photo, cv2.COLOR_BGR2HSV)                                            # 주황을 범위로 고르려고 색조가 분리된 HSV로 바꾼다
    mask = cv2.inRange(hsv, LOWER, UPPER)                                                   # 범위 안 픽셀만 흰색(255), 나머지는 검정(0)으로 남긴다
    if "open" in steps:                                                                     # 열기는 색을 뽑은 뒤 마스크에 건다. 흰 점만 깎아 조끼 밖 얼룩을 지운다
        mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))            # 3칸으로 깎았다 부풀려 조끼보다 작은 얼룩만 없앤다
    if "close" in steps:                                                                    # 닫기는 열기 다음 마스크에 건다. 조끼 안 구멍만 메우기 위해서다
        mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))           # 5칸으로 부풀렸다 깎아 끊어진 조끼 속을 채운다
    return mask                                                                             # 영역 수와 채움 비율을 셀 흰·검정 그림을 돌려준다


def count_regions(mask):                                                                    # 하얀 덩어리가 몇 개인지 센다. 조끼는 두 벌이라 2가 목표다
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)        # 안쪽 구멍은 세지 않고 바깥 윤곽만 가져온다
    return len(contours)                                                                    # 윤곽 하나당 영역 하나이므로 개수만 돌려준다


def measure_vest(mask):                                                                     # 조끼 칸을 얼마나 채웠는지, 칸 밖에 흰 점이 몇 개인지 잰다
    vest_total = sum((x2 - x1) * (y2 - y1) for x1, y1, x2, y2 in vests)                     # 두 칸을 더하면 1560칸이다. 채움 비율의 분모로 쓴다
    inside = sum(cv2.countNonZero(mask[y1:y2, x1:x2]) for x1, y1, x2, y2 in vests)          # 배열은 행(y), 열(x) 순서라 칸을 그렇게 잘라 흰 픽셀을 센다
    outside = cv2.countNonZero(mask) - inside                                               # 조끼 밖 잡음은 전체 흰 점에서 칸 안 흰 점을 뺀 값이다
    rate = inside / vest_total * 100                                                        # 힌트대로 칸 안에서 찾은 픽셀 / 1560 * 100 이 채움 비율이다
    return rate, outside                                                                    # 통과 판정에 쓰는 채움 비율과 밖 잡음만 돌려준다


def is_clear(region_count, rate, outside):                                                  # 영역 2개, 채움 99% 이상, 조끼 밖 0이면 통과로 본다
    return region_count == 2 and rate >= 99 and outside == 0                                # 세 조건이 모두 맞을 때만 참이다


def pick_shortest(passed):                                                                  # 통과한 방법 가운데 단계 수가 가장 적은 이름을 고른다
    return min(passed, key=lambda name: len(methods[name]))                                 # len(steps)가 작을수록 더 단순한 방법이다


passed = []                                                                                 # 통과한 방법 이름을 모아 마지막에 가장 짧은 것을 고른다
for name, steps in methods.items():                                                         # 주어진 순서대로 네 방법을 같은 기준으로 평가한다
    mask = make_mask(img, steps)                                                            # 그 방법의 단계만 적용한 조끼 마스크를 만든다
    region_count = count_regions(mask)                                                      # 남은 하얀 덩어리 수를 센다. 잡음이 많으면 개수가 커진다
    rate, outside = measure_vest(mask)                                                      # 조끼를 채운 비율과 칸 밖에 남은 흰 픽셀을 구한다
    label = "통과" if is_clear(region_count, rate, outside) else "-"                         # 세 기준을 모두 만족하면 통과, 아니면 막대만 찍는다
    print(f"{name}: 영역 {region_count}개 채움 {rate:.1f}% 조끼 밖 {outside} {label}")         # 방법마다 영역 수, 채움, 조끼 밖, 판정을 한 줄로 보여 준다
    if label == "통과":                                                                      # 통과한 방법만 선택 후보로 남긴다
        passed.append(name)                                                                 # 이름만 기억하면 단계 수는 methods에서 다시 셀 수 있다

chosen = pick_shortest(passed)                                                              # 통과한 것 중 단계 목록이 가장 짧은 방법을 고른다
print(f"선택: {chosen}")                                                                     # 고른 방법 이름을 출력한다
print("정리: 블러만 하면 2×2 주황 얼룩이 일부 남고 조끼 모서리가 둥글게 깎인다.")                  # 블러만 썼을 때 남는 문제를 한 줄로 적는다
