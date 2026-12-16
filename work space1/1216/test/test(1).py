import cv2

img = cv2.imread("data/cctv_day.png")            # 컬러로 읽기 → NumPy 배열
print(type(img), img.shape, img.dtype)

gray = cv2.imread("data/cctv_day.png", cv2.IMREAD_GRAYSCALE)   # 흑백으로 읽기
print(gray.shape)     
                           # 2차원
missing = cv2.imread("data/no_such_file.png")    # 없는 파일
print(missing)                                   # 에러 없이 None이 돌아온다
if missing is None:
    print("사진을 읽지 못했습니다. 경로와 파일 이름을 확인하세요.")
