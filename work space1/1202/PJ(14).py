# 목표: 시간대·PPE·점수를 고려한 다단계 분기 판정 시스템

hour = int(input("시각: "))
helmet = input("헬멧? ") == "y"
risk = int(input("점수: "))

# 1단계: 시간대
if 6 <= hour < 18:
    time_band = "주간"
elif 18 <= hour < 22:
    time_band = "저녁"
else:
    time_band = "야간"

# 2단계: 시간대 안에서 헬멧, 3단계: 위험 점수
if time_band == "야간":
    if not helmet:
        decision = "작업 불가"
        reason = "야간·헬멧 미착용"
    elif risk >= 70:
        decision = "작업 불가"
        reason = "야간 고위험"
    else:
        decision = "제한 허가"
        reason = "야간 저위험·관리자 동행"
elif not helmet:
    if risk >= 50:
        decision = "작업 불가"
        reason = "헬멧 미착용·위험 점수"
    else:
        decision = "보류"
        reason = "헬멧 착용 후 재심사"
else:
    if risk >= 80:
        decision = "작업 중지"
        reason = "고위험 점수"
    elif risk >= 50:
        decision = "조건부 허가"
        reason = "감독 하에 작업"
    else:
        decision = "작업 허가"
        reason = "조건 충족"

mark = "✅" if "허가" in decision else "❌"
print(f"{mark} [{time_band}] {decision} - {reason} (점수 {risk})")
