# 구역의 밝기 통계
# 평균은밝기, 표준편차는 고르지 않은 정도 - 전체 평균으로는 안보이는 차이가 구역에서 보인다.
import cv2

gray = cv2.imread("data/cctv_day.png", cv2.IMREAD_GRAYSCALE)
zones = {"위험구역": (180, 130, 310, 225),
"통로": (0, 103, 170, 205),
"창문": (230, 10, 300, 50)}

print("화면 전체 평균", round(gray.mean(), 1))
for name, (x1, y1, x2, y2) in zones.items():
    roi = gray[y1:y2, x1:x2]
    bright = roi >= 200                         # 밝은 픽셀 마스크
    print(f"{name} 평균 {roi.mean():.1f} 표준편차 {roi.std():.1f} "
          f"밝은 픽셀 {bright.sum()}개 ({bright.mean() * 100:.1f}%)")