# ■ 문제  작업자 교육·자격 이수 기록으로 만료·임박을 판정해 화면에 출력하고,
#         조치가 필요한 것만 CSV와 게시용 알림문으로 저장하는 도구를 AI와 함께 만들어라.
# ■ 데이터  data/certs.csv : 사번, 이름, 교육명, 이수일(YYYY-MM-DD), 유효일수
# ■ 규칙  만료일 = 이수일 + 유효일수 / 오늘 = 2026-12-11
#         남은 일수 < 0 → 만료, 0~30 → 임박, 나머지 → 정상
# ■ 순서  ① prompt_cert.md 5요소 채우기 → ② 의사코드 받고 검토 → ③ 코드 받기
#         ④ 아래에 붙여 넣고 줄마다 내 말로 주석 → ⑤ 출력 예와 비교
# ■ 출력 예
#   만료 서보건 정기안전교육 만료일 2026-11-18 남은 -23 일
#   ... (남은 일수가 적은 순)
#   상태별: {'만료': 3, '임박': 6, '정상': 3}
#   저장: alerts/cert_alerts.csv 9 건 / alerts/notice_20261211.txt
#   [교육·자격 만료 알림] 2026-12-11 기준
#   - 서보건(W010) 정기안전교육 : 23일 지남 → 해당 작업 투입 금지
#
# ===== AI로 만든 코드 - 줄마다 내 말로 주석 =====

import csv  # 이수 기록을 행 단위로 읽으려고 표준 라이브러리 csv를 쓴다
import os  # 실행 위치와 상관없이 데이터·알림 경로를 잇기 위해 os를 쓴다
from datetime import datetime, timedelta  # 이수일에 유효일수를 더하고 남은 날을 계산한다


def load_certs(path):  # 판정할 교육 이수 기록을 파일에서 가져온다
    with open(path, "r", encoding="utf-8") as file:  # 한글 이름이 깨지지 않게 utf-8로 연다
        return list(csv.DictReader(file))  # 한 행을 사번·교육명 키를 가진 딕셔너리로 바꾼다


def parse_date(text):  # 이수일 문자열을 날짜 계산이 되는 객체로 바꾼다
    return datetime.strptime(text, "%Y-%m-%d").date()  # YYYY-MM-DD 형식만 날짜로 읽는다


def calc_expire(done, days):  # 만료일은 이수일에 유효일수를 더한 날이다
    return parse_date(done) + timedelta(days=int(days))  # CSV의 유효일수는 문자이므로 정수로 바꾼다


def count_remaining(expire, today):  # 오늘부터 만료일까지 며칠인지 부호와 함께 구한다
    return (expire - parse_date(today)).days  # 음수면 만료일이 이미 지난 것이다


def judge_status(left):  # 남은 일수 숫자만으로 만료·임박·정상을 가른다
    if left < 0:  # 0보다 작으면 만료일이 오늘보다 앞이다
        return "만료"  # 해당 작업 투입 금지 대상이다
    if left <= 30:  # 0일부터 30일까지는 곧 끝난다
        return "임박"  # 30일도 임박이고 31일부터는 정상이다
    return "정상"  # 31일 이상 남으면 이번 저장 대상에서 뺀다


def check_bounds():  # 30·0·-1·31이 상태 기준과 같은지 저장 전에 확인한다
    expected = {30: "임박", 0: "임박", -1: "만료", 31: "정상"}  # 힌트의 경계 숫자와 그 결과다
    for left, status in expected.items():  # 네 경계를 같은 함수로 돌려 본다
        if judge_status(left) != status:  # 하나라도 어긋나면 집계 결과가 믿을 수 없다
            raise ValueError(f"{left}일은 {status}이어야 한다")  # 잘못된 기준으로 파일을 쓰지 않게 멈춘다
    return True  # 네 경계가 맞으면 본 판정을 진행한다


def build_record(row, today):  # 한 교육의 만료일과 상태를 한 덩어리로 만든다
    expire = calc_expire(row["이수일"], row["유효일수"])  # 규칙대로 이수일 + 유효일수를 계산한다
    left = count_remaining(expire, today)  # 오늘 2026-12-11 기준 남은 일수다
    return {  # 화면·CSV·게시문이 같은 필드를 쓰게 키를 고정한다
        "사번": row["사번"],  # 같은 이름이 있어도 사번으로 구분한다
        "이름": row["이름"],  # 게시문에 적을 이름이다
        "교육명": row["교육명"],  # 같은 사람의 교육도 행마다 따로 둔다
        "만료일": expire.isoformat(),  # 2026-11-18처럼 출력하려고 문자열로 바꾼다
        "남은": left,  # 정렬과 상태 판정에 쓰는 숫자다
        "상태": judge_status(left),  # 남은 일수로 만료·임박·정상을 붙인다
    }


def sort_records(rows, today):  # 전체 교육을 남은 일수가 적은 순으로 정렬한다
    records = [build_record(row, today) for row in rows]  # 교육마다 만료를 따로 계산한다
    return sorted(records, key=lambda rec: rec["남은"])  # 오래 지난 만료가 화면 맨 위로 오게 한다


def count_by_status(records):  # 상태별 건수를 만료·임박·정상 순으로 센다
    counts = {"만료": 0, "임박": 0, "정상": 0}  # 0건이어도 키 순서가 출력 예와 같게 미리 만든다
    for rec in records:  # 정상까지 포함한 12건을 모두 집계한다
        counts[rec["상태"]] += 1  # 그 상태 칸에 1건을 더한다
    return counts  # {'만료': 3, '임박': 6, '정상': 3} 형태로 돌려준다


def select_actions(records):  # 정상을 빼고 조치가 필요한 만료·임박만 고른다
    return [rec for rec in records if rec["상태"] != "정상"]  # 이미 남은 일수 순이라 다시 정렬하지 않는다


def format_screen(rec):  # 화면 한 줄을 출력 예와 같은 말로 만든다
    return f"{rec['상태']} {rec['이름']} {rec['교육명']} 만료일 {rec['만료일']} 남은 {rec['남은']} 일"  # 상태 이름 교육 만료일 남은일수 순이다


def format_notice_line(rec):  # 게시문에 붙일 한 사람의 조치 문장을 만든다
    who = f"{rec['이름']}({rec['사번']}) {rec['교육명']}"  # 이름 옆에 사번을 적어 동명이인을 가른다
    if rec["상태"] == "만료":  # 이미 지난 자격은 작업을 맡기면 안 된다
        return f"- {who} : {abs(rec['남은'])}일 지남 → 해당 작업 투입 금지"  # -23은 23일 지남으로 적는다
    return f"- {who} : {rec['남은']}일 남음 → 만료 전에 재교육을 예약하세요"  # 0~30일 임박도 게시 대상이다


def build_notice(actions, today):  # 게시용 알림문 전체 글을 만든다
    lines = [f"[교육·자격 만료 알림] {today} 기준"]  # 제목에 기준일을 적어 어느 날 글인지 밝힌다
    for rec in actions:  # 조치 대상만 남은 일수가 적은 순으로 적는다
        lines.append(format_notice_line(rec))  # 만료는 투입 금지, 임박은 재교육 예약이다
    return "\n".join(lines)  # 파일 한 편으로 저장할 문자열로 잇는다


def format_admin_line(records):  # 만료자만 관리자에게 어떻게 알릴지 한 줄로 적는다
    expired = [rec for rec in records if rec["상태"] == "만료"]  # 투입 금지 대상만 모은다
    names = ", ".join(f"{rec['이름']}({rec['사번']})" for rec in expired)  # 이름과 사번을 한 줄에 잇는다
    return f"관리자 통보: 만료 {len(expired)}명 {names}은 재교육 완료 전까지 해당 작업 투입을 금지하고 게시문으로 알립니다."  # 통보 방법을 한 문장으로 남긴다


def locate_certs(script_dir):  # 실행 폴더가 달라도 data/certs.csv를 찾는다
    candidates = [  # 문제 경로와 이 파일에서 프로젝트 데이터로 가는 경로를 본다
        os.path.join(os.getcwd(), "data", "certs.csv"),  # 작업 폴더의 data를 먼저 본다
        os.path.join(script_dir, "data", "certs.csv"),  # 스크립트 옆 data도 본다
        os.path.join(script_dir, "..", "..", "data", "certs.csv"),  # 실습 폴더 두 단계 위의 data를 본다
    ]
    for path in candidates:  # 실제로 있는 파일만 고른다
        if os.path.isfile(path):  # 없으면 다음 후보로 넘어간다
            return os.path.normpath(path)  # .. 를 정리한 경로를 돌려준다
    return os.path.join(os.getcwd(), "data", "certs.csv")  # 전부 없으면 문제의 상대 경로를 시도한다


def save_alert_csv(path, actions):  # 조치 대상만 CSV로 남겨 나중에 다시 연다
    os.makedirs(os.path.dirname(path), exist_ok=True)  # alerts 폴더가 없으면 만든다
    fields = ["사번", "이름", "교육명", "만료일", "남은", "상태"]  # 화면과 같은 판정 결과만 열로 남긴다
    with open(path, "w", encoding="utf-8-sig", newline="") as file:  # 엑셀에서 한글이 깨지지 않게 utf-8-sig로 연다
        writer = csv.DictWriter(file, fieldnames=fields)  # 열 순서를 고정한다
        writer.writeheader()  # 첫 줄에 열 이름을 적는다
        writer.writerows(actions)  # 만료·임박만 남은 일수 순으로 쓴다


def save_notice(path, text):  # 게시문을 텍스트 파일로 남긴다
    os.makedirs(os.path.dirname(path), exist_ok=True)  # 저장 폴더가 없으면 만든다
    with open(path, "w", encoding="utf-8") as file:  # 한글 알림문이 깨지지 않게 utf-8로 연다
        file.write(text + "\n")  # 마지막 줄 뒤에도 줄바꿈을 붙여 글을 마친다


def run_alerts():  # 읽기, 판정, 화면 출력, 저장을 한 흐름으로 실행한다
    check_bounds()  # 30·0·-1·31 경계가 맞을 때만 파일을 만든다
    today = "2026-12-11"  # 문제에서 오늘을 이 날짜로 고정한다
    script_dir = os.path.dirname(os.path.abspath(__file__))  # 알림 파일은 이 스크립트 옆에 둔다
    rows = load_certs(locate_certs(script_dir))  # 이수 기록 12건을 읽는다
    records = sort_records(rows, today)  # 남은 일수가 적은 순으로 상태를 붙인다
    actions = select_actions(records)  # 정상은 빼고 조치 9건만 남긴다
    notice = build_notice(actions, today)  # 게시문 제목과 조치 문장을 만든다
    alert_dir = os.path.join(script_dir, "alerts")  # 저장 위치는 실습 폴더의 alerts다
    save_alert_csv(os.path.join(alert_dir, "cert_alerts.csv"), actions)  # 조치 대상 CSV를 저장한다
    save_notice(os.path.join(alert_dir, "notice_20261211.txt"), notice)  # 같은 대상을 게시문으로 저장한다
    for rec in records:  # 정상까지 12건을 남은 일수 순으로 보여 준다
        print(format_screen(rec))  # 출력 예와 같은 한 줄이다
    print("상태별:", count_by_status(records))  # 만료 3, 임박 6, 정상 3을 딕셔너리로 찍는다
    print(f"저장: alerts/cert_alerts.csv {len(actions)} 건 / alerts/notice_20261211.txt")  # 건수와 파일명을 알린다
    print(notice)  # 저장한 게시문을 화면에도 그대로 보여 준다
    print(format_admin_line(records))  # 만료 3명 통보 방법을 한 줄로 보고한다


if __name__ == "__main__":  # 이 파일을 직접 실행할 때만 도구를 돌린다
    run_alerts()  # 판정과 저장을 시작한다

# ===== AI 코드 끝 =====
