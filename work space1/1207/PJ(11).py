events = [
    ("09:05", "CAM01", "정상", 25),
    ("09:20", "CAM02", "주의", 60),
    ("09:45", "CAM03", "위험", 85),
    ("10:10", "CAM01", "주의", 55),
    ("10:40", "CAM03", "위험", 92),
    ("11:15", "CAM02", "정상", 30),
]

by_cam = {}
by_hour = {}
matrix = {}
top = {}

for t, cam, kind, score in events:
    by_cam[cam] = by_cam.get(cam, 0) + 1

    hour = t[:2] + "시"
    by_hour[hour] = by_hour.get(hour, 0) + 1

    if cam not in matrix:
        matrix[cam] = {}
    matrix[cam][kind] = matrix[cam].get(kind, 0) + 1

    if score > top.get(cam, 0):
        top[cam] = score

print(f"카메라별: {by_cam}")
print(f"시간대별: {by_hour}")
for cam, kinds in matrix.items():
    print(f"  {cam}: {kinds}")
print(f"카메라별 최고 점수: {top}")