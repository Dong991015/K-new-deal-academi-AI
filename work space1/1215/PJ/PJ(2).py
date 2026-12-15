import numpy as np  # 배열 계산을 위해 numpy 라이브러리를 가져온다
import matplotlib.pyplot as plt  # 이미지 시각화를 위해 matplotlib의 pyplot을 가져온다

# 주어진 데이터 : 야간 CCTV 일부 (작업자 머리와 조명 반사)
night = np.array([[30, 35, 40, 38, 32, 30],  # 0번째 행 픽셀 밝기 값
                  [34, 80, 85, 40, 36, 31],  # 1번째 행 픽셀 밝기 값
                  [36, 82, 90, 42, 35, 33],  # 2번째 행 픽셀 밝기 값
                  [31, 36, 41, 39, 120, 125],  # 3번째 행 픽셀 밝기 값
                  [30, 33, 37, 36, 118, 122]], dtype=np.uint8)  # 0~255 범위의 uint8 배열로 생성

# ① 계산용으로 int64로 바꾸기
night_int64 = night.astype(np.int64)  # 덧셈·곱셈·뺄셈 중 오버플로가 나지 않도록 int64로 변환한다

# ② 밝기 +100 → 0~255로 자르고 → uint8
bright = np.clip(night_int64 + 100, 0, 255).astype(np.uint8)  # 100을 더한 뒤 0~255 범위로 자르고 uint8로 바꾼다

# ③ 대비 ×2.5 → 0~255로 자르고 → uint8
contrast = np.clip(night_int64 * 2.5, 0, 255).astype(np.uint8)  # 2.5를 곱해 대비를 키운 뒤 0~255로 자르고 uint8로 바꾼다

# ④ 원본 반전
inverted = (255 - night_int64).astype(np.uint8)  # 255에서 원본 값을 빼서 밝기를 반전시키고 uint8로 변환한다

# ⑤ 네 배열의 최댓값과 '값이 255인 칸 수' 출력
print(f"원본    최대 {night.max()}  255인 칸 {np.sum(night == 255)}개")  # 원본 배열의 최댓값과 255인 픽셀 수를 출력한다
print(f"+100  최대 {bright.max()}  255인 칸 {np.sum(bright == 255)}개")  # 밝기 보정 배열의 최댓값과 255인 픽셀 수를 출력한다
print(f"×2.5  최대 {contrast.max()}  255인 칸 {np.sum(contrast == 255)}개")  # 대비 보정 배열의 최댓값과 255인 픽셀 수를 출력한다
print(f"반전    최대 {inverted.max()}  255인 칸 {np.sum(inverted == 255)}개")  # 반전 배열의 최댓값과 255인 픽셀 수를 출력한다

# ⑥ uint8 그대로 +100 한 결과의 4번째 줄을 출력해 넘침 확인
overflow_row4 = (night + 100)[3]  # uint8 원본에 바로 100을 더한 배열에서 인덱스 3(4번째 줄)을 꺼낸다
print("넘침 예:", overflow_row4)  # 4번째 줄 결과를 출력해 uint8 연산 결과를 확인한다

# ⑦ 원본과 대비 보정본을 가로로 붙여 그림으로 비교
combined = np.hstack((night, contrast))  # 원본 배열과 대비 보정 배열을 좌우로 나란히 붙인다
plt.imshow(combined, cmap="gray", vmin=0, vmax=255)  # 0~255 명암 기준으로 가로로 이어 붙인 이미지를 그린다
plt.title("Original vs Contrast (x2.5)")  # 그림 제목을 설정한다
plt.axis("off")  # 축 눈금을 숨겨 이미지를 깔끔하게 표시한다
plt.show()  # 완성된 그림 창을 화면에 띄운다