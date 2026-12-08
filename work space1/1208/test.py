# # def 이름(매개변수):  →  들여쓴 줄이 함수 본문
# def greet(name):
#     print(f"{name}님, 안전 점검을 시작합니다")
# greet("김안전")            # 호출 : 이름 + 괄호
# greet("이작업")
# def add(a, b):
#     return a + b           # 결과를 돌려준다
# total = add(30, 45)
# print(total)               # 75
# def count_over(scores, limit):
#     count = 0
#     for s in scores:
#         if s > limit:
#             count += 1
#     return count

# print(count_over([78, 65, 92, 45], 70))

# def greet_workers(*names):            # 몇 명이든 튜플로 받는다
#     print(type(names), names)
#     for n in names:
#         print(f"{n}님 안전 점검 시작")
# greet_workers("김안전")
# greet_workers("이작업", "박관리")
# def configure(**options):             # 키워드 인수를 딕셔너리로 받는다
#     print(type(options))
#     for key, value in options.items():
#         print(f"  {key} = {value}")

# configure(threshold=80, sound=True)
def min_max(scores):
    return min(scores), max(scores)       # 튜플 (최저, 최고)로 돌려준다
low, high = min_max([78, 65, 92, 45])     # 5일차 언패킹으로 받는다
print(low, high)                          # 45 92
result = min_max([50, 60])
print(result, type(result))               # (50, 60) <class 'tuple'>