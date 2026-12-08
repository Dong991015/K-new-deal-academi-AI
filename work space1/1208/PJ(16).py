# 저장 위치: safety_note/day07/note_functions.py
# 카메라: (프레임별 감지 O=착용 X=미착용, 이벤트 목록)
cams = {
    "CAM01": ("OOOXOOXXXOOOOXXOOOOO",
              [{"type": "PPE미착용"}, {"type": "정상"}, {"type": "PPE미착용"}]),
    "CAM03": ("XXXXOOOOOOXXXOOOOOOO",
              [{"type": "위험구역침범"}, {"type": "PPE미착용"}]),
}


def count_violations(detections):
    """감지 문자열에서 미착용('X') 프레임 수를 반환한다."""
    count = 0
    for ch in detections:
        if ch == "X":
            count += 1
    return count


def find_alert_frames(detections, n=3):
    """'X'가 n번 연속되는 순간(streak == n)의 1부터 시작하는 프레임 번호 리스트를 반환한다."""
    alert_frames = []
    streak = 0
    for i, ch in enumerate(detections):
        if ch == "X":
            streak += 1
            if streak == n:
                alert_frames.append(i + 1)
        else:
            streak = 0
    return alert_frames


def count_by(events, key):
    """이벤트 리스트에서 지정한 key 값별 발생 건수를 딕셔너리로 반환한다."""
    counts = {}
    for event in events:
        if key in event:
            val = event[key]
            counts[val] = counts.get(val, 0) + 1
    return counts


def summarize(name, detections, events):
    """카메라별 일일 요약 3줄을 리스트로 반환한다."""
    total = len(detections)
    violations = count_violations(detections)
    rate = round(violations / total * 100) if total > 0 else 0
    alerts = find_alert_frames(detections, n=3)
    event_counts = count_by(events, "type")

    event_summary = ", ".join(f"{k} {v}건" for k, v in event_counts.items()) if event_counts else "없음"

    return [
        f"[{name}] 위반 {violations}/{total}프레임 ({rate}%)",
        f"  연속 알림 프레임: {alerts}",
        f"  이벤트 집계: {event_summary}",
    ]


if __name__ == "__main__":
    for cam_name, (detections, events) in cams.items():
        for line in summarize(cam_name, detections, events):
            print(line)

    cam03_detections, _ = cams["CAM03"]
    print(f"CAM03 2연속 기준: {find_alert_frames(cam03_detections, n=2)}")