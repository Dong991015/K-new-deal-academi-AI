import os

# (1) 오늘 쓸 폴더 3개 만들기
for folder in ["events", "snapshots", "reports"]:
    os.makedirs(folder, exist_ok=True)
    print(folder, "준비:", os.path.exists(folder))

# (2) 날짜별 이벤트 파일 경로
day = "20261203"
path = os.path.join("events", day + ".csv")
print("경로:", path)
print("이미 있나?", os.path.exists(path))

# (3) 스냅샷 이름에서 확장자 분리 → 이미지만
for name in ["snap_001.jpg", "snap_002.png", "memo.txt"]:
    stem, ext = os.path.splitext(name)
    if ext in (".jpg", ".png"):
        print("  이미지:", stem)