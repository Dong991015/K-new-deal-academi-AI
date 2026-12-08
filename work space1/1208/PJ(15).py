raw = ["85", " 42 ", "", "120", "-5", "63"]


def parse_score(text):
    cleaned = text.strip()
    if cleaned == "":
        return None, "빈 값"
    return int(cleaned), None


def normalize(score):
    if score < 0:
        return 0
    if score > 100:
        return 100
    return score


def to_grade(score):
    if score >= 70:
        return "위험"
    if score >= 50:
        return "주의"
    return "정상"


def process(text):
    score, err = parse_score(text)
    if err is not None:
        return None, None, err

    norm_score = normalize(score)
    grade = to_grade(norm_score)
    return norm_score, grade, None


def process_all(texts):
    counts = {}
    for text in texts:
        score, grade, err = process(text)
        if err is not None:
            print(f"{text!r} -> 오류: {err}")
            continue

        print(f"{text!r} -> {score}점 {grade}")
        counts[grade] = counts.get(grade, 0) + 1

    return counts


result = process_all(raw)
print("등급별:", result)