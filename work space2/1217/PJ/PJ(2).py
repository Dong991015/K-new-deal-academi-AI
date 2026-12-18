import numpy as np                                                                    # 수치 계산과 배열 처리를 위해 넘파이 라이브러리를 불러옴
import cv2                                                                          # 이미지 읽기와 색상 변환, 마스크 처리를 위해 OpenCV 라이브러리를 불러옴

# 주어진 데이터
photos = {"day": cv2.imread("data/cctv_day.png"), "night": cv2.imread("data/cctv_night.png")}  # 낮과 밤 CCTV 이미지를 딕셔너리에 담아 한 번에 관리함
vests = [(60, 120, 80, 170), (190, 160, 206, 195)]                                  # 조끼 두 벌의 좌표 (x1, y1, x2, y2)를 리스트로 저장함
v_list = [120, 80, 40, 20]                                                          # 조끼 검출 성능을 비교해 볼 명도(V) 하한 후보들을 리스트로 정의함
TOTAL = 1560                                                                        # 조끼 두 벌 영역에 해당하는 전체 픽셀(칸) 수를 상수로 지정함

# 여기에 코드를 작성하세요
hsv_photos = {name: cv2.cvtColor(img, cv2.COLOR_BGR2HSV) for name, img in photos.items()}      # 밝기 변화에 덜 민감하게 색을 판별하려고 BGR 이미지를 HSV 색 공간으로 변환함

print(f"  day 조끼 HSV {hsv_photos['day'][140, 70]}")                               # 낮 사진의 조끼 좌표 (x=70, y=140) 픽셀 HSV 값을 출력함
print(f"  night 조끼 HSV {hsv_photos['night'][140, 70]}")                           # 밤 사진의 같은 조끼 좌표 (x=70, y=140) 픽셀 HSV 값을 밤낮 비교용으로 출력함

passed_v = []                                                                       # 낮과 밤 모두 조끼를 95% 이상 검출한 V 하한 값을 모을 빈 리스트를 만듦[cite: 1]

for v in v_list:                                                                    # 시험할 V 하한 값들을 하나씩 꺼내어 검출 성능을 순서대로 확인함[cite: 1]
    both_ok = True                                                                  # 현재 V 하한이 낮과 밤 모두 95% 이상 검출 기준을 통과했는지 기록하는 변수임[cite: 1]
    for name in ["day", "night"]:                                                   # 같은 V 하한 조건으로 낮 사진과 밤 사진을 차례로 검사함[cite: 1]
        hsv_img = hsv_photos[name]                                                  # 현재 검사 중인 낮 또는 밤의 HSV 이미지를 가져옴
        lower = np.array([5, 100, v], dtype=np.uint8)                               # 조끼 색상(H, S) 범위와 현재 실험 중인 V 하한을 묶어 최소 기준 배열을 만듦[cite: 1]
        upper = np.array([25, 255, 255], dtype=np.uint8)                             # 조끼 색상의 최대 허용 범위(H, S, V 상한)를 배열로 지정함
        mask = cv2.inRange(hsv_img, lower, upper)                                   # 지정한 HSV 범위 안에 들어오는 픽셀은 흰색(255), 나머지는 검정(0)인 마스크를 만듦[cite: 1]

        vest_mask = np.zeros_like(mask, dtype=np.uint8)                            # 조끼 두 벌 영역만 따로 표시할 빈 마스크 배열을 생성함
        for x1, y1, x2, y2 in vests:                                                # 조끼 두 벌의 사각형 좌표를 하나씩 꺼내 반복함
            vest_mask[y1:y2, x1:x2] = mask[y1:y2, x1:x2]                            # 넘파이 슬라이싱(행=y, 열=x)으로 조끼 영역 안의 검출 결과만 복사함[cite: 1]

        outside_mask = mask.copy()                                                  # 전체 마스크에서 조끼 영역을 제외한 바깥 영역을 구하기 위해 복사본을 만듦
        for x1, y1, x2, y2 in vests:                                                # 조끼 두 벌의 사각형 영역을 순회함
            outside_mask[y1:y2, x1:x2] = 0                                          # 조끼 내부 픽셀을 0으로 지워 조끼 밖 오검출 픽셀만 남김

        found_vest = cv2.countNonZero(vest_mask)                                    # 조끼 영역 안에서 검출된(0이 아닌) 픽셀 수를 셈[cite: 1]
        found_outside = cv2.countNonZero(outside_mask)                              # 조끼 밖 배경에서 잘못 검출된 픽셀 수를 셈[cite: 1]

        print(f"  V {v:3d} {name:5s} 조끼 {found_vest:4d} / {TOTAL} 조끼 밖 {found_outside}") # 현재 V 하한과 낮/밤별 조끼 검출 수 및 조끼 밖 오검출 수를 출력함[cite: 1]

        if found_vest < TOTAL * 0.95:                                              # 조끼 픽셀을 95% 미만으로 찾았는지 비교 연산으로 확인함[cite: 1]
            both_ok = False                                                         # 기준(95%)에 못 미치면 해당 V 하한은 통과하지 못한 것으로 표시함[cite: 1]

    if both_ok:                                                                     # 낮과 밤 사진 모두에서 조끼를 95% 이상 찾았을 때만 실행함[cite: 1]
        passed_v.append(v)                                                          # 조건을 만족한 V 하한 값을 결과 리스트에 추가함[cite: 1]

best_v = max(passed_v)                                                              # 통과한 V 하한 중 가장 큰 값을 골라 불필요한 어두운 픽셀을 더 많이 걸러냄[cite: 1]
print(f"  통과한 V 하한: {passed_v}")                                                # 95% 이상 검출 기준을 통과한 V 하한 목록을 출력함[cite: 1]
print(f"  선택: {best_v} - 낮과 밤의 조끼를 찾으면서 어두운 픽셀은 가장 많이 거른다") # 선택한 최적 V 하한 값과 그 이유를 한 줄로 출력함[cite: 1]