exit_cmds = ["q", "quit", "종료"]
total = 0

while True:
    cmd = input("위험 점수 입력 (q로 종료): ").strip().lower()
    if cmd in exit_cmds:
        print("종료")
        break
    elif not cmd:              # 빈 입력은 무시하고 다시 묻기
        continue
    total += int(cmd)
    print(f"입력 {cmd}점, 누적 {total}점")

print(f"최종 누적 {total}점")