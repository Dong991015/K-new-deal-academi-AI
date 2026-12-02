# 목표: 위험 점수에 따라 5단계 메시지·색상·조치를 분기한다

score = int(input("위험 점수: "))

if score >= 90:
    grade, action = "매우위험", "작업 즉시 중지"
elif score >= 70:
    grade, action = "위험", "즉시 조치"
elif score >= 50:
    grade, action = "주의", "현장 점검"
elif score >= 30:
    grade, action = "관심", "모니터링 강화"
else:
    grade, action = "정상", "정상 운영 유지"

print(f"{grade} ({score}점) - {action}")
