# 목표: match-case로 이벤트 종류·등급·구역 분기를 작성한다

event = input("이벤트 종류 (화재/추락/PPE/위험감지): ").strip()
grade = input("등급 (A/B/C/D/F): ").strip().upper()
zone = input("구역 (A/B/C): ").strip().upper()

match event:
    case "화재":
        event_msg = "소화 및 대피"
    case "추락":
        event_msg = "구조 및 작업 중지"
    case "PPE":
        event_msg = "보호구 착용 확인"
    case "위험감지":
        event_msg = "현장 확인"
    case _:
        event_msg = "정상 처리"

match grade:
    case "A" | "B":
        grade_msg = "우수"
    case "C":
        grade_msg = "보통"
    case "D" | "F":
        grade_msg = "개선 필요"
    case _:
        grade_msg = "미정"

match zone:
    case "A":
        zone_msg = "고위험 구역"
    case "B":
        zone_msg = "일반 작업 구역"
    case "C":
        zone_msg = "출입 제한 구역"
    case _:
        zone_msg = "구역 미정"

print(f"[{zone}구역 / {zone_msg}] {event} - {event_msg}")
print(f"등급 {grade}: {grade_msg}")
