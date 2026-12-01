# worker = "김동건"
# camera = "CAM02"
# score = 77
# conf = 0.92

# print(f"[위험] {camera} {worker} {score}점")

# print(f"[PPE] {worker}: {conf:.2f}")
# print(f"[PPE] {worker}: {conf*100:.1f}%")
age1 = input("작업자 1 나이: ")
age2 = input("작업자 2 나이: ")
print(f"DEBUG: age1=(age1), type={type(age1)}")

total = age1 + age2
print(f"DEBUG: total={total}")

age1 = int(input("작업자 1: "))
age2 = int(input("작업자 2: "))
print(f"평균: {age1+age2/2}")