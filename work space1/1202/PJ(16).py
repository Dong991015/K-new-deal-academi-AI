# 목표: 안전모 착용을 판정하고 현장 관제 노트에 저장한다

from datetime import datetime

high_zones = ["고소작업장", "크레인 하부"]

name = input("이름: ").strip()
helmet = input("안전모 착용? (y/n): ").strip().lower() == "y"
zone = input("구역: ").strip()

if not name:
    result = "⚠️ 이름 없음"
elif helmet:
    result = f"✅ {name} 착용 - 진입 허용"
elif zone in high_zones:
    result = f"🚨 {name} 고위험 구역 미착용"
else:
    result = f"⚠️ {name} 미착용 - 착용 후 진입"

print(result)
