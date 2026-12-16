import cv2  # OpenCV 영상 처리 라이브러리를 불러옴

# 주어진 데이터
img = cv2.imread("data/cctv_day.png")  # 지정한 경로의 이미지를 읽어와 배열로 저장함
x, y = 70, 112  # 원본 이미지에서 안전모가 위치한 x(가로), y(세로) 좌표를 설정함

h, w, _ = img.shape  # 원본 이미지의 높이(h)와 너비(w) 크기를 구함(채널 수는 사용하지 않음)

# ① 원본 안전모 좌표 (70, 112)의 픽셀 출력
orig_pixel = img[y, x]  # OpenCV는 [세로(y), 가로(x)] 순서로 접근하므로 원본 좌표의 BGR 픽셀 값을 꺼냄
print(f"원본: ({x}, {y}) {orig_pixel}")  # 원본 좌표와 해당 위치의 픽셀 값을 출력 형식에 맞춰 보여줌

# ② 가로 640 화면의 좌표를 계산해 그 픽셀 출력
new_w = 640  # 목표 화면의 가로 길이를 640으로 지정함
scale = new_w / w  # 새 가로 길이를 원래 가로 길이로 나누어 크기 변경 비율을 계산함
new_h = round(h * scale)  # 비율에 맞춰 새로운 세로 길이를 계산하고 반올림해 정수로 만듦
img_640 = cv2.resize(img, (new_w, new_h))  # 계산한 새 가로·세로 크기로 이미지를 리사이즈함
x_640, y_640 = round(x * scale), round(y * scale)  # 원본 좌표에 비율을 곱하고 반올림해 640 화면에서의 좌표를 구함
print(f"640 화면: ({x_640}, {y_640}) {img_640[y_640, x_640]}")  # 640 화면의 새 좌표와 그 위치의 픽셀 값을 출력함

# ③ 좌우 반전 화면의 좌표를 계산하고, 원본 픽셀과 완전히 같은지 확인
img_flip = cv2.flip(img, 1)  # flipCode 1을 넣어 이미지를 좌우로 뒤집음
x_flip, y_flip = w - 1 - x, y  # 좌우 반전 시 가로 위치가 반대쪽 끝에서부터 세어지므로 w - 1 - x로 새 x좌표를 계산함(y는 동일)
same_flip = (img_flip[y_flip, x_flip] == orig_pixel).all()  # 반전된 이미지의 새 좌표 픽셀이 원본 픽셀과 3채널 모두 같은지 확인함
print(f"좌우 반전: ({x_flip}, {y_flip}) {same_flip}")  # 좌우 반전 좌표와 원본 픽셀 일치 여부를 출력함

# ④ 180도 회전 화면의 좌표를 계산하고, 원본 픽셀과 완전히 같은지 확인
img_180 = cv2.rotate(img, cv2.ROTATE_180)  # 이미지를 180도 회전시킴
x_180, y_180 = w - 1 - x, h - 1 - y  # 180도 회전은 좌우·상하가 모두 뒤집히므로 x는 w - 1 - x, y는 h - 1 - y로 계산함
same_180 = (img_180[y_180, x_180] == orig_pixel).all()  # 180도 회전 이미지의 새 좌표 픽셀이 원본 픽셀과 모두 같은지 확인함
print(f"180도 회전: ({x_180}, {y_180}) {same_180}")  # 180도 회전 좌표와 원본 픽셀 일치 여부를 출력함

# ⑤ 세 좌표를 각각 원본 좌표로 되돌려 모두 (70, 112)인지 확인
restored_640 = (round(x_640 / scale), round(y_640 / scale))  # 640 화면 좌표를 크기 비율로 다시 나누어 원래 좌표로 복원함
restored_flip = (w - 1 - x_flip, y_flip)  # 좌우 반전 좌표를 같은 공식(w - 1 - x)에 넣어 원래 x좌표로 되돌림
restored_180 = (w - 1 - x_180, h - 1 - y_180)  # 180도 회전 좌표를 같은 공식(w - 1 - x, h - 1 - y)에 넣어 원래 좌표로 되돌림

print(f"640 → 원본: {restored_640 == (x, y)}")  # 640 화면에서 복원한 좌표가 처음 (70, 112)과 같은지 True/False로 출력함
print(f"반전 → 원본: {restored_flip == (x, y)}")  # 좌우 반전에서 복원한 좌표가 처음 (70, 112)과 같은지 True/False로 출력함
print(f"180도 → 원본: {restored_180 == (x, y)}")  # 180도 회전에서 복원한 좌표가 처음 (70, 112)과 같은지 True/False로 출력함

# 변형된 화면들을 이미지 파일로 저장
cv2.imwrite("out_640.png", img_640)  # 가로 640으로 크기를 바꾼 이미지를 out_640.png 파일로 저장함
cv2.imwrite("out_flip.png", img_flip)  # 좌우 반전된 이미지를 out_flip.png 파일로 저장함
cv2.imwrite("out_180.png", img_180)  # 180도 회전된 이미지를 out_180.png 파일로 저장함