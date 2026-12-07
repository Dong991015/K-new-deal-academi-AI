events = [("CAM01", "김안전", 30),
          ("CAM03", "이작업", 65),
          ("CAM01", "박관리", 78),
          ("CAM02", "김안전", 82)]

# (1) 카메라별 이벤트 수
cam_counts = {}
for cam, name, score in events:
    cam_counts[cam] = cam_counts.get(cam, 0) + 1

# (2) items()로 출력
for cam, cnt in cam_counts.items():
    print(f"{cam}: {cnt}건")

# (3) keys / values
print("카메라 목록:", list(cam_counts.keys()))
print(f"총: {sum(cam_counts.values())}건")