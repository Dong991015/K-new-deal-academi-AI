import numpy as np  # 좌표 평균, 흰 범례, 이미지 이어 붙이기를 위해 넘파이를 불러옴
import cv2  # 사진 읽기, 구역 칠하기, 선·글자 그리기에 OpenCV를 불러옴

# 주어진 데이터 : 색은 (B, G, R)
img = cv2.imread("data/cctv_day.png")  # 안내도를 그릴 낮 CCTV 원본을 읽음
zones = [{"name": "DANGER", "color": (0, 0, 255),  # 1번 위험구역. 빨강은 (B, G, R)에서 파랑이 0, 빨강이 255
          "points": [[180, 130], [290, 130], [310, 150], [310, 225], [180, 225]]},  # 위험구역 꼭짓점. 좌표 순서는 (x, y)
         {"name": "PATH", "color": (0, 160, 0), "points": [[0, 103], [170, 103], [170, 205], [0, 205]]},  # 2번 통로. 초록
         {"name": "WINDOW", "color": (200, 100, 0), "points": [[230, 10], [300, 10], [300, 50], [230, 50]]}]  # 3번 창문. 파란 계열

overlay = img.copy()  # 원본은 나중 비교·섞기에 그대로 두고, 색은 사본에만 칠함
for zone in zones:  # 세 구역을 먼저 전부 칠함. 섞기는 이 반복 밖에서 한 번만 해야 색이 흐려지지 않음
    polygon = np.array(zone["points"], dtype=np.int32)  # 꼭짓점 목록을 OpenCV가 그리는 정수 배열로 바꿈
    cv2.fillPoly(overlay, [polygon], zone["color"])  # 그 다각형 안을 구역 색으로 가득 채움

view = cv2.addWeighted(overlay, 0.35, img, 0.65, 0)  # 칠한 색 35%와 원본 65%를 한 번만 섞어, 사람도 비치는 반투명 화면을 만듦

font = cv2.FONT_HERSHEY_SIMPLEX  # 번호와 영문 이름에 쓸 기본 글꼴. 한글은 putText로 쓰면 깨질 수 있어 영문만 씀
for number, zone in enumerate(zones, start=1):  # 리스트 순서대로 번호 1, 2, 3을 붙여 구역을 하나씩 처리
    polygon = np.array(zone["points"], dtype=np.int32)  # 경계선, 번호 위치, 넓이에 같은 꼭짓점 배열을 다시 만듦
    color = zone["color"]  # 경계선과 번호 테두리에 쓸 이 구역의 색
    cv2.polylines(view, [polygon], True, color, 2)  # 꼭짓점을 닫아 이어 두께 2의 경계선을 그림. True는 마지막 점과 첫 점을 연결
    center = polygon.mean(axis=0)  # 꼭짓점들의 x 평균, y 평균이 번호가 놓일 중심
    cx, cy = int(round(center[0])), int(round(center[1]))  # 그리기 좌표는 정수라서 평균을 반올림
    cv2.circle(view, (cx, cy), 11, (255, 255, 255), -1)  # 번호가 바닥색에 묻히지 않게 중심을 반지름 11의 흰 원으로 채움. 두께 -1은 채우기
    cv2.circle(view, (cx, cy), 11, color, 2)  # 어떤 구역 번호인지 알게 원 테두리를 구역 색으로 그림
    label = str(number)  # 원 안에 쓸 번호 글자 "1", "2", "3"
    (tw, th), _ = cv2.getTextSize(label, font, 0.5, 1)  # 번호를 원 한가운데 두려고 글자의 가로·세로를 먼저 잼
    cv2.putText(view, label, (cx - tw // 2, cy + th // 2), font, 0.5, (0, 0, 0), 1, cv2.LINE_AA)  # 검은 번호를 중심에 씀. 위치는 글자의 왼쪽 아래
    mask = np.zeros(img.shape[:2], dtype=np.uint8)  # 이 구역 픽셀만 세려고 원본과 같은 크기의 검은 마스크를 만듦
    cv2.fillPoly(mask, [polygon], 255)  # 구역 안만 흰색 255로 채움
    area = cv2.countNonZero(mask)  # 0이 아닌 칸의 개수가 칠해진 구역의 넓이
    print(f"{number} {zone['name']} 번호 위치 ({cx}, {cy}) 넓이 {area}")  # 번호, 영문 이름, 번호 위치, 넓이를 한 줄로 출력

_, width = img.shape[:2]  # 범례 가로를 화면 가로와 맞추려고 너비를 꺼냄. 세로는 60으로 새로 만듦
legend = np.full((60, width, 3), 255, dtype=np.uint8)  # 높이 60의 흰 범례. 채널이 3장이어야 아래 np.vstack이 가능함
for number, zone in enumerate(zones, start=1):  # 범례에도 같은 순서로 색 칸, 번호, 영문 이름을 씀
    x = 6 + (number - 1) * 106  # 세 항목이 가로 320 안에서 겹치지 않게 시작 x를 106씩 띄움
    cv2.rectangle(legend, (x, 18), (x + 22, 42), zone["color"], -1)  # 그 구역 색을 보여 주는 작은 색 칸. 두께 -1은 안을 채움
    cv2.putText(legend, f"{number} {zone['name']}", (x + 28, 36), font, 0.38, (0, 0, 0), 1, cv2.LINE_AA)  # 색 칸 오른쪽에 번호와 영문 이름을 검은색으로 씀

guide = np.vstack([view, legend])  # 안내도 아래에 흰 범례를 이어 붙임. 가로와 채널 수가 같아야 붙음
cv2.imwrite("zone_map.png", guide)  # 완성된 구역 안내도를 zone_map.png로 저장
print(f"안내도: {img.shape} → {guide.shape}")  # 붙이기 전 원본 크기와 붙인 뒤 크기를 (세로, 가로, 채널)로 출력
