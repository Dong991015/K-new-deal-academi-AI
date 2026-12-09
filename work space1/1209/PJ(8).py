import os
os.makedirs("notes", exist_ok=True)

# (1) 한글을 cp949로 저장
with open("notes/cp949_memo.txt", "w", encoding="cp949") as f:
    f.write("A구역 헬멧 미착용\n")

# (2) utf-8로 읽으면? → 에러를 잡아 이유 출력
try:
    with open("notes/cp949_memo.txt", "r", encoding="utf-8") as f:
        print(f.read())
except UnicodeDecodeError:
    print("utf-8로는 못 읽음 → 저장한 약속표(cp949)와 다르다")

# (3) 저장한 약속표로 읽어 utf-8로 다시 저장 (통일)
with open("notes/cp949_memo.txt", "r", encoding="cp949") as f:
    text = f.read()
with open("notes/utf8_memo.txt", "w", encoding="utf-8") as f:
    f.write(text)
print("utf-8로 변환 저장:", text.strip())

# (4) 없는 파일이면 빈 리스트
def read_lines(path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.readlines()
    except FileNotFoundError:
        return []

print(len(read_lines("notes/utf8_memo.txt")), len(read_lines("notes/none.txt")))