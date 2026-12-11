def count_by_hour(violations):  # 위반 목록을 시별 건수로 센다
    counts = {}  # 시(정수)마다 건수를 담을 딕셔너리를 만든다
    for v in violations:  # 위반을 한 건씩 본다
        hour = int(v["시각"].split(":")[0])  # 콜론 앞이 시다. "08"은 8, "10"은 10이 된다
        counts[hour] = counts.get(hour, 0) + 1  # 같은 시면 건수를 1 더한다
    return dict(sorted(counts.items()))  # 정수 키라 8, 9, 10 순이다. 문자열이면 "10"이 "9"보다 앞이다


def peak_hour(violations):  # 가장 많은 시와 그 건수를 돌려준다
    counts = count_by_hour(violations)  # 시별 건수를 먼저 만든다
    if not counts:  # 위반이 없으면 빈 딕셔너리다. max는 빈 값에서 오류가 난다
        return None, 0  # 위반이 없을 때의 반환이다
    hour = max(counts, key=counts.get)  # 건수가 가장 큰 시를 고른다
    return hour, counts[hour]  # (시, 건수)를 돌려준다


sample = [{"시각": "08:10"}, {"시각": "08:55"}, {"시각": "09:25"}, {"시각": "10:30"}, {"시각": "10:31"}, {"시각": "10:59"}]  # 8시 2건, 9시 1건, 10시 3건
print(count_by_hour(sample), peak_hour(sample))  # 요청 결과 {8: 2, 9: 1, 10: 3} (10, 3)을 확인한다
print(peak_hour([]))  # 위반이 없으면 (None, 0)인지 확인한다
