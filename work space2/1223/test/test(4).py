# 다른방법으로다시세어보기
# 반복문으로직접센결과와Pandas의결과가같으면믿을수있다-서로다른방법으로세는것이검산이
# 이다

data={'name':10}

result=data.get('irum','no-key')
print(result)
data=data.get('name','no-key')+1
print(data)
# value=data['irum']
# print(value)