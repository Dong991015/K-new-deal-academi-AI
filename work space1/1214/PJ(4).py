# ■ 문제  24시간 위반 건수 배열을 인덱싱·슬라이싱해 시간대별로 나누고 합계·피크를 구한다
#
# ■ 사용할 것  (AI에게 요청할 때 이 범위 안에서만 쓰라고 조건을 주세요)
#   - 배열[i], 배열[-i]
#   - 배열[start:stop:step]
#   - sum / max / min / mean / argmax
#   - f-string
#
# ■ 할 일
#   ① 하루 합계, 평균(소수 둘째 자리), 가장 많은 시각과 건수
#   ② 업무시간 8시 ~ 17시 구간 배열과 합, 하루 대비 비율(%)
#   ③ 오전 8~11시 합 / 오후 13~17시 합 중 더 많은 쪽
#   ④ 출근 직전 3시간(5·6·7시)과 퇴근 후(18시 ~ 끝) 합
#   ⑤ 마지막 4시간, 짝수 시각만, 뒤집은 배열의 앞 3개
#
# ■ 출력 예
#   합계 45건, 평균 1.88건, 피크 8시 9건
#   업무시간: [9 5 3 2 1 4 5 3 2 1] 합 35건 (78%)
#   오전 19건 > 오후 15건 → 오전이 더 많다
#   출근 전: [1 2 6] / 퇴근 후 합: 1
#   마지막 4시간: [0 0 0 0]
#   짝수 시각: [0 0 0 2 9 3 1 5 2 1 0 0]
#   뒤집어 앞 3개: [0 0 0]
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

import numpy as np

# 주어진 데이터 : 0번 칸 = 0시, 23번 칸 = 23시
hourly = np.array([0, 0, 0, 0, 0, 1, 2, 6, 9, 5, 3, 2,
                   1, 4, 5, 3, 2, 1, 1, 0, 0, 0, 0, 0])

# 여기에 코드를 작성하세요

total = np.sum(hourly)  # 0시부터 23시까지 칸을 전부 더해 하루 합계를 구한다
average = np.mean(hourly)  # 합을 24칸으로 나눈 값이 시간당 평균이다
peak_hour = np.argmax(hourly)  # 제일 큰 칸의 번호가 가장 많이 난 시각이다
peak_count = hourly[peak_hour]  # 그 시각 칸을 집어 피크 건수를 꺼낸다
print(f"합계 {total}건, 평균 {average:.2f}건, 피크 {peak_hour}시 {peak_count}건")  # 합계, 소수 둘째 자리 평균, 피크를 한 줄로 보여 준다

work = hourly[8:18]  # 8시부터 17시까지라서 18시 앞에서 자른다
work_sum = np.sum(work)  # 업무시간 칸만 따로 더한다
work_ratio = work_sum / total * 100  # 업무시간 합이 하루 합계에서 차지하는 비율을 퍼센트로 만든다
print(f"업무시간: {work} 합 {work_sum}건 ({work_ratio:.0f}%)")  # 구간 배열, 합, 반올림한 비율을 출력한다

morning = hourly[8:12]  # 오전은 8시부터 11시까지라 12시 앞에서 자른다
afternoon = hourly[13:18]  # 오후는 13시부터 17시까지라 점심 12시는 빼 둔다
morning_sum = np.sum(morning)  # 오전 네 칸을 더한다
afternoon_sum = np.sum(afternoon)  # 오후 다섯 칸을 더한다
if morning_sum > afternoon_sum:  # 오전 합이 더 크면 오전 문장으로 간다
    print(f"오전 {morning_sum}건 > 오후 {afternoon_sum}건 → 오전이 더 많다")  # 오전 쪽이 많다고 적는다
elif afternoon_sum > morning_sum:  # 오후 합이 더 크면 오후 문장으로 간다
    print(f"오전 {morning_sum}건 < 오후 {afternoon_sum}건 → 오후가 더 많다")  # 오후 쪽이 많다고 적는다
else:  # 두 합이 같으면 비긴 문장으로 간다
    print(f"오전 {morning_sum}건 = 오후 {afternoon_sum}건 → 같다")  # 어느 쪽도 많지 않다고 적는다

before_work = hourly[5:8]  # 출근 직전인 5시, 6시, 7시 세 칸이다
after_work = hourly[18:]  # 18시부터 배열 끝까지가 퇴근 후다
after_sum = np.sum(after_work)  # 퇴근 후는 배열 대신 합만 필요해서 더한다
print(f"출근 전: {before_work} / 퇴근 후 합: {after_sum}")  # 출근 전 세 칸과 퇴근 후 합을 한 줄에 붙인다

last_four = hourly[-4:]  # 끝에서 네 칸, 20시부터 23시를 음수 위치로 자른다
even_hours = hourly[::2]  # 0시부터 한 칸씩 건너뛰어 짝수 시각만 고른다
flipped_head = hourly[-1:-4:-1]  # 23시에서 21시 쪽으로 거꾸로 세 칸, 뒤집은 배열의 앞 3개와 같다
print(f"마지막 4시간: {last_four}")  # 하루 끝 네 시간을 보여 준다
print(f"짝수 시각: {even_hours}")  # 짝수 시 위반만 보여 준다
print(f"뒤집어 앞 3개: {flipped_head}")  # 뒤에서부터 세 칸을 보여 준다
