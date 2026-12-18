import os  # 폴더 생성 및 경로 조합을 위해 os 모듈을 불러온다
import cv2  # 이미지 읽기와 색상 변환, 저장을 위해 OpenCV 모듈을 불러온다
import numpy as np  # 저장된 이미지와 원본 배열이 완전히 같은지 비교하기 위해 numpy를 불러온다

# 주어진 데이터 : 마지막은 없는 파일
files = ["data/cctv_day.png", "data/cctv_night.png", "data/cctv_cam9.png"]  # 점검할 CCTV 이미지 파일 경로 목록을 만든다

os.makedirs("evidence", exist_ok=True)  # 증거 이미지를 저장할 evidence 폴더를 만들고 이미 있어도 오류가 나지 않게 한다

evidence_names = ["cam1.png", "cam2.png"]  # 정상 읽기에 성공한 사진을 저장할 파일명 목록을 준비한다
day_img = None  # 주간 사진 배열을 나중에 픽셀 확인에 쓰기 위해 미리 None으로 초기화한다
saved_pairs = []  # 저장 후 원본과 다시 읽은 이미지를 비교하기 위해 (원본, 저장경로) 쌍을 담을 리스트를 만든다

for idx, path in enumerate(files, start=1):  # 파일 목록을 1번부터 번호를 매겨 하나씩 순회한다
    img = cv2.imread(path)  # 현재 경로의 이미지를 BGR 형식 배열로 읽어온다
    if img is None:  # 파일이 없거나 손상되어 읽기에 실패했는지 확인한다
        print(f"{idx}. 읽기 실패: {path}")  # 실패한 파일 번호와 경로를 출력한다
        continue  # 실패한 파일은 크기 출력이나 저장을 건너뛰고 다음 파일로 넘어간다

    h, w = img.shape[:2]  # 이미지 배열 shape의 앞 두 값인 세로(h)와 가로(w) 길이를 꺼낸다
    print(f"{idx}. 읽기 성공: {path} {w}×{h}")  # 성공 메시지와 함께 파일 경로 및 가로×세로 크기를 출력한다

    if path == "data/cctv_day.png":  # 현재 읽은 사진이 주간 사진인지 확인한다
        day_img = img  # 주간 사진 원본을 별도 변수에 저장해 둔다

    ev_idx = len(saved_pairs)  # 지금까지 저장한 정상 이미지 개수를 인덱스로 사용한다
    if ev_idx < len(evidence_names):  # 저장할 증거 파일명 개수 범위 안에 있는지 확인한다
        save_path = os.path.join("evidence", evidence_names[ev_idx])  # evidence 폴더와 증거 파일명을 합쳐 저장 경로를 만든다
        cv2.imwrite(save_path, img)  # 읽어온 원본 이미지를 증거 저장 경로에 파일로 기록한다
        saved_pairs.append((img, save_path))  # 나중에 다시 읽어서 비교할 수 있도록 원본 배열과 저장 경로를 기록한다

    reloaded = cv2.imread(save_path)  # 방금 저장한 증거 이미지를 디스크에서 다시 읽어온다
    is_same = reloaded is not None and np.array_equal(img, reloaded)  # 재로딩 성공 여부와 모든 픽셀 값이 원본과 같은지 검사한다
    print(f"   저장 후 원본과 같은가: {is_same}")  # 원본과 저장본의 완전 일치 여부를 True 또는 False로 출력한다

if day_img is not None:  # 주간 사진이 정상적으로 읽혔는지 확인한다
    bgr_pixel = day_img[140, 70]  # 조끼 위치인 x=70, y=140 좌표의 BGR 픽셀 값을 배열[y, x] 형태로 꺼낸다
    b, g, r = int(bgr_pixel[0]), int(bgr_pixel[1]), int(bgr_pixel[2])  # 파랑(B), 초록(G), 빨강(R) 채널 값을 각각 정수로 분리한다
    print(f"조끼 파랑 {b} 초록 {g} 빨강 {r}")  # 파랑·초록·빨강 채널 값을 순서대로 출력한다

    rgb_img = cv2.cvtColor(day_img, cv2.COLOR_BGR2RGB)  # 주간 이미지 전체를 BGR 순서에서 RGB 순서로 변환한다
    rgb_pixel = rgb_img[140, 70]  # 변환된 RGB 이미지에서 같은 좌표(x=70, y=140)의 픽셀 값을 가져온다
    print(f"BGR: {bgr_pixel} → RGB: {rgb_pixel}")  # 변환 전 BGR 픽셀과 변환 후 RGB 픽셀을 나란히 출력해 순서가 뒤집혔는지 확인한다