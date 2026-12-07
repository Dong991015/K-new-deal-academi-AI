
events = [
    ("09:00", "CAM01", "정상"),
    ("09:15", "CAM02", "위험"),
    ("09:30", "CAM01", "위험"),
    ("09:45", "CAM02", "정상"),
    ("10:00", "CAM01", "정상"),
    ("10:15", "CAM02", "정상"),
]

workers = {
    "W001": "김안전",
    "W002": "이작업",
}

camera_codes = {
    "CAM01": (120, 80),
    "CAM02": (300, 150),
}

active_cameras = {"CAM01", "CAM02"}

danger_counts = {}
for time, cam, status in events:
    if status == "위험":
        danger_counts[cam] = danger_counts.get(cam, 0) + 1

morning_workers = {"김안전", "이작업"}
afternoon_workers = {"이작업", "박관리"}
full_day_workers = morning_workers & afternoon_workers

cam02_x, cam02_y = camera_codes["CAM02"]
print(f"이벤트 {len(events)}건, 마지막 {events[-1][0]} / W002 = {workers['W002']} / CAM02 위치 x={cam02_x}, y={cam02_y}")
print(f"CAM03 켜짐? {'CAM03' in active_cameras} / 카메라별 위험: {danger_counts} / 종일 근무: {full_day_workers}")