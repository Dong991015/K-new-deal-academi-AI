import numpy as np  # 픽셀을 숫자 표로 읽고 계산하려고 NumPy를 불러온다
from PIL import Image  # png 사진 파일을 열려고 Pillow의 Image를 불러온다
import matplotlib.pyplot as plt  # 비교 화면을 그림 파일로 저장하려고 pyplot을 불러온다

# 주어진 데이터 : data/cctv_day.png (세로 240 × 가로 320 컬러 사진)
PATH = "data/cctv_day.png"  # 읽어 올 사진 파일의 위치를 한곳에 적어 둔다

# ① 사진 불러오기 → shape·dtype, '가로 × 세로' 출력
img = np.array(Image.open(PATH))  # 사진을 열어 (세로, 가로, 색) 3차원 숫자 배열로 바꾼다
print(img.shape, img.dtype)  # 배열 크기와 숫자 종류가 (240, 320, 3) uint8인지 확인한다
print(f"가로 {img.shape[1]} × 세로 {img.shape[0]}")  # shape는 세로가 먼저라서 가로는 1번, 세로는 0번 칸을 꺼낸다

# ② 작업자 1 안전모(x=70, y=112)와 조끼(x=70, y=140) 픽셀의 R, G, B
helmet = img[112, 70]  # 배열 순서는 [y, x]라서 안전모 위치의 빨강·초록·파랑 세 숫자를 꺼낸다
vest = img[140, 70]  # 같은 가로 위치에서 아래쪽인 조끼 픽셀의 색 숫자 세 개를 꺼낸다
print(f"안전모: {helmet} / 조끼: {vest}")  # 두 위치의 색이 어떻게 다른지 한 줄로 보여 준다

# ③ 빨강 채널만 꺼내 shape 확인
red = img[:, :, 0]  # 모든 칸에서 0번 채널(빨강)만 잘라 색이 빠진 2차원 배열로 만든다
print(f"빨강 채널: {red.shape}")  # 채널이 빠져 (세로, 가로)만 남았는지 크기를 확인한다

# ④ 흑백 변환(가중치 0.299, 0.587, 0.114) → uint8
weights = np.array([0.299, 0.587, 0.114])  # 눈이 느끼는 밝기 비율로 빨강·초록·파랑 가중치를 준비한다
gray = (img * weights).sum(axis=2).astype(np.uint8)  # 색마다 가중치를 곱하고 채널 방향으로 더한 뒤 0~255 정수로 맞춘다

# ⑤ 흑백 반전, 200 이상 밝은 픽셀만 남긴 화면, 밝은 픽셀 수와 비율
inverted = 255 - gray  # 255에서 밝기를 빼 밝은 곳은 어둡게, 어두운 곳은 밝게 뒤집는다
bright_mask = gray >= 200  # 밝기가 200 이상인 칸만 True인 조건표를 만든다
bright = np.where(bright_mask, gray, 0)  # 밝은 칸은 원래 밝기를 두고, 어두운 칸은 0(검정)으로 지운다
bright_count = bright_mask.sum()  # True는 1로 더해지므로 밝은 픽셀이 몇 개인지 센다
bright_ratio = bright_mask.mean() * 100  # True 비율(0~1)을 구한 뒤 퍼센트로 바꾼다
print(f"밝은 픽셀 {bright_count}개 ({bright_ratio:.1f}%)")  # 개수와 소수 첫째 자리 비율을 출력한다

# ⑥ 흑백·반전·밝은 픽셀 세 장을 가로로 이어 compare.png 저장
compare = np.hstack([gray, inverted, bright])  # 세로 칸 수가 같은 세 화면을 왼쪽에서 오른쪽으로 이어 붙인다
print(f"비교 화면: {compare.shape}")  # 가로가 320의 3배인 (240, 960)이 되었는지 확인한다
plt.imsave("compare.png", compare, cmap="gray", vmin=0, vmax=255)  # 0은 검정, 255는 흰색으로 고정해 한 장의 png로 저장한다
