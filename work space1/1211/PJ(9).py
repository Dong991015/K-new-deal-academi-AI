import csv, json, os
from datetime import datetime

def load_json(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def load_access(path):
    with open(path, "r", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def to_time(hhmm):
    return datetime.strptime("2026-12-03 " + hhmm, "%Y-%m-%d %H:%M")

def check_entry(row, workers):
    """입장 한 건의 위반 유형 리스트"""
    info = workers.get(row["사번"])
    if info is None:
        return ["미등록"]
    found = []
    if row["구역"] not in info["허가구역"]:
        found.append("미허가구역")
    if not info["안전교육"]:
        found.append("교육미이수")
    if row["헬멧"] != "Y" or row["조끼"] != "Y":
        found.append("PPE미착용")
    return found

def check_stays(rows, config):
    """체류초과·퇴장누락 위반 리스트 (시각, 사번, 구역, 유형)"""
    inside, found = {}, []
    for r in rows:
        key = (r["사번"], r["구역"])
        if r["방향"] == "IN":
            inside[key] = r["시각"]
        elif key in inside:
            t_in = inside.pop(key)
            minutes = (to_time(r["시각"]) - to_time(t_in)).total_seconds() / 60
            if minutes > config["zones"][r["구역"]]["max_stay_min"]:
                found.append((t_in, r["사번"], r["구역"], "체류초과"))
    for key, t_in in inside.items():
        found.append((t_in, key[0], key[1], "퇴장누락"))
    return found

def analyze(rows, workers, config):
    found = []
    for r in rows:
        if r["방향"] == "IN":
            for kind in check_entry(r, workers):
                found.append((r["시각"], r["사번"], r["구역"], kind))
    found = found + check_stays(rows, config)
    result = []
    for t, wid, zone, kind in sorted(found):
        name = workers.get(wid, {}).get("이름", "미등록자")
        result.append({"시각": t, "사번": wid, "이름": name, "구역": zone, "유형": kind})
    return result

def count_by(items, key):
    counts = {}
    for it in items:
        counts[it[key]] = counts.get(it[key], 0) + 1
    return counts

def make_report(rows, violations):
    by_kind = count_by(violations, "유형")
    by_name = count_by(violations, "이름")
    top_kind = sorted(by_kind.items(), key=lambda kv: kv[1], reverse=True)[0]
    top_zone = sorted(count_by([v for v in violations if v["유형"] == top_kind[0]], "구역").items(),
                      key=lambda kv: kv[1], reverse=True)[0][0]
    repeat = [n for n, c in by_name.items() if c >= 3]
    entries = len([r for r in rows if r["방향"] == "IN"])
    lines = [f"오늘 입장 {entries}건에서 위반 {len(violations)}건이 확인되었습니다.",
             f"가장 많은 위반은 {top_kind[0]}({top_kind[1]}건)이며 {top_zone}에서 가장 많았습니다.",
             f"위반 3건 이상 작업자({', '.join(repeat)})는 면담과 교육이 필요합니다."]
    return {"date": "2026-12-03", "입장": entries, "위반": len(violations),
            "유형별": by_kind, "작업자별": by_name, "구역별": count_by(violations, "구역"),
            "보고": lines, "상세": violations}

# ===== [10일차 추가] =====

def count_by_hour(violations):  # 위반이 몰린 시를 찾으려고 시간대별 건수를 센다
    counts = {}  # 시(정수)별 건수를 담는다. "08"처럼 문자열로 두면 정렬이 어긋난다
    for v in violations:  # 위반 한 건씩 시각에서 시만 뽑는다
        hour = int(v["시각"].split(":")[0])  # "08:10"의 콜론 앞 08을 정수 8로 바꾼다
        counts[hour] = counts.get(hour, 0) + 1  # 그 시가 처음이면 0에서 시작해 1건을 더한다
    return dict(sorted(counts.items()))  # 7시부터 오름차순이라 정답 표와 바로 비교된다


def peak_hour(violations):  # 순찰을 늘릴 시를 고르려고 가장 많은 시간대를 찾는다
    counts = count_by_hour(violations)  # 28번에서 검증한 시별 건수를 그대로 쓴다
    if not counts:  # 위반이 없으면 max가 오류를 낸다
        return None, 0  # 보고 문장을 만들지 않도록 빈 결과를 돌려준다
    hour = max(counts, key=counts.get)  # 건수가 가장 큰 시 하나를 고른다
    return hour, counts[hour]  # 보고 문장에 쓸 시와 건수를 함께 돌려준다


def add_hour_to_report(report, violations):  # 기존 make_report는 고치지 않고 시간대 결과만 뒤에 붙인다
    report["시간대별"] = count_by_hour(violations)  # 리포트 JSON에 시간대별 건수 키를 넣는다
    hour, count = peak_hour(violations)  # 관리자 문장에 넣을 최다 시와 건수를 가져온다
    if hour is None:  # 위반이 없으면 순찰을 늘릴 시가 없다
        return report  # 기존 보고 세 문장만 유지한 채 돌려준다
    sentence = f"위반이 가장 많은 시간대는 {hour}시({count}건)로, 이 시간 순찰을 늘려야 합니다."  # 8시처럼 몰린 시에 순찰을 늘리라고 알린다
    report["보고"].append(sentence)  # 기존 보고 리스트 맨 뒤에 한 줄만 추가한다
    return report  # 시간대 키와 보고 문장이 반영된 리포트를 돌려준다

# ===== [10일차 추가 끝] =====

workers = load_json("data/workers.json")
config = load_json("data/config.json")
rows = load_access("data/access_log.csv")
violations = analyze(rows, workers, config)
report = make_report(rows, violations)
report = add_hour_to_report(report, violations)  # 9일차 보고를 유지한 채 시간대별 키와 순찰 문장을 붙인다

folder = os.path.join("safety_note", "day09")
os.makedirs(folder, exist_ok=True)
with open(os.path.join(folder, "access_report_20261203.json"), "w", encoding="utf-8") as f:
    json.dump(report, f, ensure_ascii=False, indent=2)

print("유형별:", report["유형별"])
print("작업자별:", report["작업자별"])
print("구역별:", report["구역별"])
print("시간대별:", report["시간대별"])  # 정답 {7: 1, 8: 7, 9: 4, 10: 2, 11: 2, 12: 2}와 비교한다
for v in violations[:5]:
    print(" ", v["시각"], v["이름"], v["구역"], v["유형"])
print("  ... 총", len(violations), "건")
print("[관리자 보고]")
for line in report["보고"]:
    print(" ", line)
