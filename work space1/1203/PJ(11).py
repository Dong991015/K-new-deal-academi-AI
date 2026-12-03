night, morning, regular, late = 0, 0, 0, 0

for hour in range(24):
    if hour <= 5:
        status, limit = "🌙 심야", 50
        night += 1
    elif hour <= 8:
        status, limit = "🌅 아침 점검", 60
        morning += 1
    elif hour <= 17:
        status, limit = "⭐ 정규 작업", 70
        regular += 1
    else:
        status, limit = "🌃 야간", 60
        late += 1
    print(f"{hour:02d}:00 {status} (경보 기준 {limit}점)")

print(f"심야 {night}h, 아침 {morning}h, 정규 {regular}h, 야간 {late}h")
