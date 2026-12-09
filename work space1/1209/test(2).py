import csv, os
os.makedirs("events", exist_ok=True)
rows = [["시각", "구역", "유형", "심각도"],
["14:23", "A구역", "헬멧미착용", "상"],
["14:25", "B구역", "위험구역침범", "중"]]
with open("events/today.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.writer(f)                  #writer() 쓰기모드
    writer.writerows(rows)                 # 여러 줄을 한 번에 쓰기(한 줄에 한 개씩은 writerow)
with open("events/today.csv", "r", encoding="utf-8") as f:
    reader = csv.reader(f)                  #한줄씩 쉼표로 잘라주는 리스트
    header = next(reader)                  # 첫 줄(헤더)만 꺼내기
    for row in reader:
        print(row[1], row[2])              # 구역, 유형
