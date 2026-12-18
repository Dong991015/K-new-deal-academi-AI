import cv2  # 이미지 읽기와 저장 같은 컴퓨터 비전 기능을 쓰기 위해 OpenCV 라이브러리를 불러옴

img = cv2.imread("data/cctv_day.png")  # 지정한 경로의 이미지를 읽어서 넘파이 배열(세로, 가로, BGR) 형태로 가져옴
points = {"안전모": (70, 112), "조끼": (70, 140), "창문": (250, 30)}  # 픽셀 색상을 확인할 지점 이름과 (x, y) 좌표를 딕셔너리로 묶음
boxes = [(60, 106, 22, 94), (190, 148, 18, 69), (290, 190, 60, 70)]  # 잘라낼 영역 3개의 (x, y, w, h) 정보를 리스트로 준비함

h_img, w_img = img.shape[:2]  # 이미지 전체의 세로(높이)와 가로(너비) 길이만 꺼내서 화면 경계 기준을 잡음

for name, (x, y) in points.items():  # 지점 딕셔너리를 순회하면서 이름과 (x, y) 좌표를 튜플 언패킹으로 한 번에 꺼냄
    bgr = img[y, x]  # OpenCV 배열은 [y, x] 순서로 접근하므로 해당 지점의 B, G, R 픽셀 값을 읽어옴
    print(f"  {name} (x={x}, y={y}) → {bgr}")  # 지점 이름과 좌표, 해당 위치의 BGR 색 값을 출력함


def to_xyxy(box):  # (x, y, w, h) 형태의 박스를 시작점·끝점 좌표 (x1, y1, x2, y2)로 변환하는 함수다
    x, y, w, h = box  # 박스 튜플의 값 4개를 x, y, w, h 변수로 각각 풀어냄
    x1 = x  # 왼쪽 위 모서리의 x좌표는 시작 x와 같음
    y1 = y  # 왼쪽 위 모서리의 y좌표는 시작 y와 같음
    x2 = x + w  # 오른쪽 아래 모서리의 x좌표는 시작 x에 가로 길이 w를 더해서 구함
    y2 = y + h  # 오른쪽 아래 모서리의 y좌표는 시작 y에 세로 길이 h를 더해서 구함
    return x1, y1, x2, y2  # 변환한 네 개의 좌표를 반환함


def crop(image, box):  # 박스 좌표를 화면 안으로 맞춘 뒤 해당 구역만 복사해서 잘라내는 함수다
    h, w = image.shape[:2]  # 자를 대상 이미지의 세로 높이와 가로 너비를 먼저 확인함
    x1, y1, x2, y2 = to_xyxy(box)  # 박스를 (x1, y1, x2, y2) 좌표 형태로 먼저 변환함
    x1 = max(0, min(x1, w))  # x1이 0보다 작아지지 않고 이미지 가로 너비 w를 넘지 않도록 범위를 제한함
    y1 = max(0, min(y1, h))  # y1이 0보다 작아지지 않고 이미지 세로 높이 h를 넘지 않도록 범위를 제한함
    x2 = max(0, min(x2, w))  # x2도 화면 왼쪽(0)과 오른쪽 끝(w) 사이에 맞도록 범위를 제한함
    y2 = max(0, min(y2, h))  # y2도 화면 위쪽(0)과 아래쪽 끝(h) 사이에 맞도록 범위를 제한함
    cropped = image[y1:y2, x1:x2].copy()  # 슬라이싱으로 구역을 자른 뒤 원본 이미지와 분리되도록 .copy()로 복사함
    return cropped  # 잘라낸 영역 이미지를 반환함


for idx, box in enumerate(boxes, start=1):  # 박스 3개를 1번부터 번호를 매기면서 순서대로 처리함
    _, _, orig_w, orig_h = box  # 원래 박스의 가로(w)와 세로(h) 크기를 비교용으로 언패킹함
    x1, y1, x2, y2 = to_xyxy(box)  # 출력 예시에 표시할 (x1, y1, x2, y2) 좌표를 계산함
    cropped_img = crop(img, box)  # 화면 안으로 보정한 좌표 기준으로 실제 이미지를 잘라냄
    cv2.imwrite(f"crop{idx}.png", cropped_img)  # 잘라낸 결과를 crop1.png, crop2.png, crop3.png 파일로 저장함
    crop_h, crop_w = cropped_img.shape[:2]  # 실제로 잘려 나온 이미지의 세로와 가로 크기를 확인함
    clipped_msg = " ← 화면 밖 잘림" if (crop_w != orig_w or crop_h != orig_h) else ""  # 원래 가로·세로와 다르면 화면 밖 잘림 문구를 붙임
    print(f"  박스 {idx}: ({x1}, {y1}, {x2}, {y2}) → {cropped_img.shape}{clipped_msg}")  # 변환된 좌표와 최종 잘린 이미지의 shape를 출력함