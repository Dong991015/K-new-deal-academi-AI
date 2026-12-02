# (1) 단순 분류
score = int(input("위험 점수: "))
if score >= 70:
    status = "위험"
else:
    status = "안전"

# (2) 메시지도 변수에 담기
if score >= 70:
    action = "즉시 조치 필요"
else:
    action = "관찰 유지"
print(f"[{status}] 점수 {score} - {action}")

# (3) PPE 착용 분기
has_helmet = input("헬멧 착용? (y/n): ") == "y"
if has_helmet:
    print("헬멧 착용 - 진입 허용")
else:
    print("헬멧 미착용 - 진입 차단")