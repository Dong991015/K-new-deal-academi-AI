# 리스트 생성
# scores = [78, 85, 92, 65, 70]
# workers = ["김안전", "이작업", "박관리"]

# # 인덱싱 (0부터 시작, 음수 가능)
# print(scores[0]) 
# # 78 (첫 번째)
# print(scores[1]) # 70 (마지막)
# # 값 변경 (문자열과 다르게 가변!)
# scores[0] = 100

alp = ["a", "b", "c", "d"]
alp2 =["e", "f", "g", "h"]
alp.extend(alp2)
print(alp)