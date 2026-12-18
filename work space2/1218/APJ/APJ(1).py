import os                                                                              # 폴더를 만들고 저장 경로를 잇기 위해 운영체제 도구를 불러온다
import csv                                                                             # 실험 결과를 엑셀에서 열 수 있는 표 파일로 남기기 위해 불러온다
import cv2                                                                             # 사진 읽기, 블러, 이진화, 흰 픽셀 세기를 위해 OpenCV를 불러온다

# 주어진 데이터
gray = cv2.imread("data/cctv_noise.png", cv2.IMREAD_GRAYSCALE)                         # 색이 아니라 밝기만 필요해서 흑백으로 읽는다
helmets = [(63, 108, 77, 120), (192, 150, 204, 160)]                                   # 안전모 (x1, y1, x2, y2)
window = (228, 8, 302, 52)                                                             # 창문
FOLDER = os.path.join("safety_note", "day15")                                          # 15일차 노트를 저장할 폴더 경로를 만든다

blur = cv2.medianBlur(gray, 5)                                                         # 소금·후추처럼 튀는 점 잡음을 중앙값으로 먼저 눌러 이진화가 흔들리지 않게 한다
helmet_total = sum((x2 - x1) * (y2 - y1) for x1, y1, x2, y2 in helmets)                # 안전모 칸의 전체 픽셀 수(288)를 구해 검출률의 분모로 쓴다
rows = []                                                                              # CSV에 한 줄씩 넣을 실험 결과를 모아 둘 빈 리스트다
good = []                                                                              # 기준을 통과한 임계값만 모아 사용 가능 구간을 찾기 위한 리스트다

for thresh in range(110, 251, 20):                                                     # 110부터 250까지 20씩 올려 8단계 임계값을 시험한다
    _, binary = cv2.threshold(blur, thresh, 255, cv2.THRESH_BINARY)                    # 임계값보다 밝으면 흰색(255), 어두우면 검정(0)으로 가른다
    helmet_found = sum(cv2.countNonZero(binary[y1:y2, x1:x2]) for x1, y1, x2, y2 in helmets)  # 안전모 칸 안에서 흰색으로 잡힌 픽셀을 모두 더한다
    wx1, wy1, wx2, wy2 = window                                                        # 창문 좌표를 풀어 배열에서 행(y)·열(x) 순서로 자르기 쉽게 한다
    window_found = cv2.countNonZero(binary[wy1:wy2, wx1:wx2])                          # 창문 빛은 안전모가 아니므로 따로 세어 오검출에서 뺀다
    false_count = cv2.countNonZero(binary) - helmet_found - window_found               # 오검출 = 전체 흰 픽셀 - 안전모 - 창문
    rate = helmet_found / helmet_total * 100                                           # 안전모 칸 중 몇 퍼센트를 찾았는지 검출률로 바꾼다
    label = "사용 가능" if rate >= 90 and false_count <= 100 else "제외"                 # 검출률 90% 이상이고 오검출 100픽셀 이하면 쓰고, 아니면 버린다
    print(f"{thresh} 검출률 {rate:.1f}% 오검출 {false_count} {label}")                   # 임계값마다 검출률, 오검출, 판정을 한 줄로 보여 준다
    rows.append([thresh, f"{rate:.1f}", false_count, label])                           # 같은 숫자를 CSV 한 행으로 저장할 수 있게 리스트에 넣는다
    if label == "사용 가능":                                                            # 통과한 임계값만 구간의 시작·끝·가운데를 고르는 재료로 남긴다
        good.append(thresh)                                                            # 사용 가능한 임계값을 오름차순 그대로 추가한다

os.makedirs(FOLDER, exist_ok=True)                                                     # 저장 폴더가 없으면 만들고, 이미 있으면 그대로 둔다
path = os.path.join(FOLDER, "threshold_log.csv")                                       # 실험표를 남길 CSV 파일 경로를 만든다
with open(path, "w", encoding="utf-8-sig", newline="") as file:                        # 엑셀에서 한글이 깨지지 않게 utf-8-sig로 새로 연다
    writer = csv.writer(file)                                                          # 리스트 한 줄을 쉼표로 나눠 쓰는 도구를 만든다
    writer.writerow(["임계값", "검출률", "오검출", "판정"])                                # 열 이름을 첫 행에 적어 표의 뜻을 바로 알 수 있게 한다
    writer.writerows(rows)                                                             # 8단계 실험 결과를 한 번에 이어서 기록한다

print(f"사용 가능한 구간: {good[0]} ~ {good[-1]}")                                       # 통과한 값 중 가장 낮은 값과 가장 높은 값을 구간으로 보여 준다
chosen = good[len(good) // 2]                                                          # 사용 가능 목록의 가운데 값을 골라 밝기가 조금 변해도 버티게 한다
print(f"선택: {chosen} - 구간의 가운데라 밝기가 조금 변해도 여유가 있다")                    # 고른 임계값과 그 이유를 한 줄로 출력한다
