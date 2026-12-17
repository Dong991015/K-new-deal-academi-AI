import numpy as np  # 조끼 색의 하한·상한을 숫자 묶음으로 만들기 위해 넘파이를 불러옴
import cv2  # 사진 읽기, 색 마스크, 픽셀 개수 세기에 OpenCV를 불러옴

# 주어진 데이터 : 박스 (x, y, 가로, 세로)
photos = {"day": cv2.imread("data/cctv_day.png"), "orange": cv2.imread("data/cctv_orange.png")}  # 낮 사진과 주황 설비 사진을 이름과 함께 읽음
targets = {"day": [{"label": "사람", "box": (60, 106, 22, 94)},  # 낮 사진의 첫 사람 박스 (x, y, 가로, 세로)
                   {"label": "사람", "box": (190, 148, 18, 69)},  # 낮 사진의 둘째 사람 박스
                   {"label": "설비", "box": (235, 145, 60, 55)}],  # 사람과 비교하려고 넣은 설비 박스
           "orange": [{"label": "사람", "box": (60, 106, 22, 94)},  # 주황 사진의 사람 박스, 낮과 같은 위치
                      {"label": "설비 덮개", "box": (245, 163, 40, 28)}]}  # 조끼와 색이 비슷할 수 있는 설비 덮개 박스


def make_vest_mask(img):  # 사진 전체에서 조끼 색만 흰색으로 남기는 마스크를 만드는 함수
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)  # 밝기보다 색으로 고르려고 BGR을 색상·채도·명도(HSV)로 바꿈
    lower = np.array([5, 120, 120], dtype=np.uint8)  # 이전 실습에서 조끼로 본 주황의 H·S·V 하한
    upper = np.array([20, 255, 255], dtype=np.uint8)  # 같은 조끼 색의 H·S·V 상한
    return cv2.inRange(hsv, lower, upper)  # 범위 안은 255, 밖은 0인 마스크를 한 장만 만들어 돌려줌


def cut_torso(mask, box):  # 박스 전체가 아니라 몸통(세로 10~70%)만 잘라 조끼 자리를 보는 함수
    x, y, w, h = box  # 박스 (x, y, 가로, 세로)를 계산에 쓰기 쉽게 나눔
    y1 = y + round(h * 0.1)  # 머리 쪽을 빼려고 위에서 세로의 10%만큼 내려간 시작 줄
    y2 = y + round(h * 0.7)  # 다리 쪽을 빼려고 위에서 세로의 70% 지점을 끝 줄로 잡음
    return mask[y1:y2, x:x + w]  # 행은 y, 열은 x이므로 몸통 사각형만 잘라 돌려줌


def calc_vest_ratio(piece):  # 잘라 낸 조각에서 조끼 색 픽셀 비율(%)을 계산하는 함수
    if piece.size == 0:  # 칸이 없으면 0으로 나눌 수 없어서 비율 0으로 끝냄
        return 0.0  # 픽셀이 없으면 조끼 색도 없는 것으로 봄
    return cv2.countNonZero(piece) / piece.size * 100  # 흰 픽셀 수 / 조각 칸 수 × 100 = 비율


def judge_vest(ratio):  # 비율을 과제 기준 세 단계 문구로 바꾸는 함수
    if ratio >= 60:  # 60% 이상이면 몸통에 조끼 색이 충분함
        return "조끼 색 있음"  # 있음으로 판정
    elif ratio >= 20:  # 20% 이상 60% 미만이면 일부만 잡혀 확신하기 어려움
        return "재확인"  # 다시 확인해야 하는 판정
    return "조끼 색 없음"  # 20% 미만이면 조끼 색이 거의 없음


def format_box_line(label, ratio, verdict):  # 종류, 비율, 판정을 출력 예와 같은 한 줄로 만드는 함수
    line = f"    {label} {round(ratio)}% {verdict}"  # 네 칸 들여 쓰고, 비율은 소수점 없이 반올림
    if label != "사람" and verdict == "조끼 색 있음":  # 사람이 아닌데 조끼 색이 많으면 색만으로 착각할 수 있음
        return line + " ← 색이 비슷한 물체"  # 비슷한 색 물체라는 표시를 줄 끝에 붙임
    return line  # 사람이거나 조끼 색이 아니면 기본 한 줄만 돌려줌


def build_report(labels):  # 색만으로 착용을 확정하면 안 되는 이유를 보고 문장으로 만드는 함수
    if not labels:  # 조끼 색이 잡힌 비사람 물체가 없으면 그 사실을 알림
        return "[관리자 보고] 조끼와 같은 색으로 잡힌 다른 물체는 없습니다. 그래도 색상만으로 착용을 확정하지 않습니다."
    shown = labels[0] if len(labels) == 1 else ", ".join(labels)  # 하나면 그 이름, 여러 개면 쉼표로 이어 붙임
    return f"[관리자 보고] {shown}도 조끼와 같은 색으로 잡힙니다. 색상은 참고로만 쓰고 착용 여부는 사람이 확인해야 합니다."


similar_labels = []  # 사람이 아닌데 '조끼 색 있음'으로 나온 이름을 모아 둘 리스트
for photo_name, img in photos.items():  # 낮 사진, 주황 사진을 이름과 이미지로 하나씩 처리
    print(photo_name)  # 지금 보는 사진 이름을 먼저 출력
    mask = make_vest_mask(img)  # 이 사진의 조끼 색 마스크는 한 번만 만들고 박스마다 다시 씀
    for target in targets[photo_name]:  # 이 사진의 탐지 박스를 앞에서부터 하나씩 봄
        label = target["label"]  # 박스 종류(사람, 설비, 설비 덮개)를 꺼냄
        piece = cut_torso(mask, target["box"])  # 마스크에서 그 박스의 몸통 10~70%만 잘라 냄
        ratio = calc_vest_ratio(piece)  # 잘린 조각의 조끼 색 비율(%)을 계산
        verdict = judge_vest(ratio)  # 비율을 있음 / 재확인 / 없음으로 판정
        print(format_box_line(label, ratio, verdict))  # 종류, 비율, 판정을 한 줄로 출력
        if label != "사람" and verdict == "조끼 색 있음":  # 사람이 아닌 박스가 조끼 색으로 잡힌 경우만 기록
            similar_labels.append(label)  # 보고 문장에 넣을 물체 이름을 추가

print(build_report(similar_labels))  # 색만으로는 착용을 확정할 수 없는 이유를 마지막에 보고
