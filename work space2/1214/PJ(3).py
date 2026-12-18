# ■ 문제  생성 함수로 이미지 크기의 배열 4장을 만들고, 그림으로 확인한 뒤 PNG 파일로 저장한다
#
# ■ 사용할 것  (AI에게 요청할 때 이 범위 안에서만 쓰라고 조건을 주세요)
#   - np.zeros / np.full / np.arange / reshape / astype
#   - np.random.seed, np.random.randint
#   - plt.imshow, plt.show, plt.imsave
#   - for문, 리스트
#
# ■ 할 일
#   ① 검은 캔버스 : 세로 60 × 가로 80, uint8
#   ② 회색 캔버스 : 같은 크기, 모두 128
#   ③ 밝기 계단 : 0부터 32씩 8단계 → 2행 4열, uint8
#   ④ 가짜 CCTV 바닥 : seed 42, 80 이상 121 미만 정수, 세로 60 × 가로 80
#   ⑤ 네 배열의 이름·shape·dtype·최소·최대 출력
#   ⑥ 네 배열을 canvas_검정.png 같은 이름으로 저장 (0 = 검정, 255 = 흰색 고정)
#
# ■ 출력 예
#   검정 (60, 80) uint8 0 0
#   회색 (60, 80) uint8 128 128
#   계단 (2, 4) uint8 0 224
#   CCTV (60, 80) uint8 80 120
#   [[  0  32  64  96]
#    [128 160 192 224]]
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

import numpy as np
import matplotlib.pyplot as plt

# 여기에 코드를 작성하세요

black = np.zeros((60, 80)).astype(np.uint8)  # 60행 80열을 전부 0으로 채워 검은 화면을 만든다
gray = np.full((60, 80), 128).astype(np.uint8)  # 같은 크기를 128로 채워 회색 화면을 만든다
steps = np.arange(0, 256, 32).reshape(2, 4).astype(np.uint8)  # 0부터 32씩 8개를 2행 4열 계단으로 접는다
np.random.seed(42)  # 시드를 42로 고정해 실행할 때마다 같은 바닥이 나오게 한다
cctv = np.random.randint(80, 121, size=(60, 80)).astype(np.uint8)  # 80 이상 121 미만 정수로 가짜 CCTV 바닥을 만든다
names = ["검정", "회색", "계단", "CCTV"]  # 출력 순서와 파일 이름에 쓸 네 화면의 이름이다
canvases = [black, gray, steps, cctv]  # 이름과 같은 순서로 네 배열을 한 리스트에 담는다
for index in range(len(names)):  # 네 화면을 앞에서부터 하나씩 본다
    pixels = []  # 이번 화면의 칸 값을 모아 최소와 최대를 찾을 리스트다
    for row in canvases[index]:  # 화면을 한 행씩 꺼낸다
        for value in row:  # 그 행의 칸을 왼쪽부터 하나씩 꺼낸다
            pixels.append(value)  # 칸 밝기를 리스트 끝에 붙인다
    low = pixels[0]  # 첫 칸을 최소 후보로 잡아 둔다
    high = pixels[0]  # 첫 칸을 최대 후보로 잡아 둔다
    for value in pixels:  # 모은 칸을 다시 보며 최소와 최대를 고른다
        if value < low:  # 지금까지보다 더 어두운 칸이면
            low = value  # 최소를 그 칸의 밝기로 바꾼다
        if value > high:  # 지금까지보다 더 밝은 칸이면
            high = value  # 최대를 그 칸의 밝기로 바꾼다
    print(f"{names[index]} {canvases[index].shape} {canvases[index].dtype} {low} {high}")  # 이름, 모양, 자료형, 최소, 최대를 한 줄로 보여 준다
print(steps)  # 계단만 출력 예와 같은 2행 4열로 한 번 더 보여 준다
for index in range(len(names)):  # 네 화면을 다시 돌며 창으로 보여주고 파일로 남긴다
    plt.imshow(canvases[index], cmap="gray", vmin=0, vmax=255)  # 0은 검정, 255는 흰색으로 고정해 화면에 그린다
    plt.imsave(f"canvas_{names[index]}.png", canvases[index], cmap="gray", vmin=0, vmax=255)  # 같은 밝기 기준으로 PNG 파일에 저장한다
    plt.show()  # 방금 그린 그림을 창으로 띄운다
