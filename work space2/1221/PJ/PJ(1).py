# 구역이 B구역이거나 C구역인 자료의
# 이벤트ID, 구역, 유형을 출력하시오.

import pandas as pd                                                          # 데이터 분석용 pandas 라이브러리를 불러옴

PATH = "data/events_raw.csv"                                                 # 읽을 CSV 파일 경로를 상수로 지정함

df = pd.read_csv(PATH, encoding="utf-8-sig", dtype={"작업자번호": str})       # 한글 BOM 깨짐 방지와 작업자번호 앞자리 0 유지를 위해 문자열로 읽음

cols = ["이벤트ID", "구역", "유형"]                                            # 출력할 열 목록을 미리 정의해 중복과 오타를 줄임
filtered = df[df["구역"].isin(["B구역", "C구역"])][cols]                      # 구역이 B구역 또는 C구역인 행만 걸러내고 필요한 열만 선택함

print(filtered.to_string(index=False))                                       # 행 번호 없이 전체 결과를 깔끔하게 출력해 누락을 막음
print("--------------------------------")
result=df[  (df['구역']=='B구역')  | (df['구역']=='C구역')         # 교수님 정답코드
         ][
            ['이벤트ID', '발생시각', '구역', '유형']
          ].head(5)
print(result)
print("--------------------------------")
# 구역이 B구역이고 유형이 안전모 미착용인 자료를 출력하시오.

mask = (df["구역"] == "B구역") & (df["유형"] == "안전모 미착용")               # 두 조건을 동시에 만족하는 행만 고르는 논리 마스크를 만듦
result = df.loc[mask]                                                        # 조건에 맞는 행을 추출해 전체 열을 확인할 수 있게 함

print(result.to_string(index=False))                                         # 행 번호 없이 전체 결과를 깔끔하게 출력해 누락을 막음

# 작업자번호는 문자로 유지하고, B구역과 C구역 자료만 필터링한 뒤
# 이벤트ID, 발생시각, 구역, 유형을 추출해 위에서 5개만 출력하시오.

print(df["작업자번호"].dtype)                                                 # 작업자번호가 글자로 읽혔는지 확인해, 0055의 앞자리 0이 사라지지 않았는지 본다

bc_only = df[df["구역"].isin(["B구역", "C구역"])]                                  # isin은 구역이 B구역이거나 C구역인 행만 남겨, 요청한 두 구역 자료만 고른다

picked_cols = ["이벤트ID", "발생시각", "구역", "유형"]                              # 출력할 열 이름을 미리 적어, 필요한 네 열만 빠짐없이 고르게 한다

bc_picked = bc_only[picked_cols]                                             # 걸러 낸 표에서 이벤트ID, 발생시각, 구역, 유형만 꺼내 불필요한 열을 뺀다

top5 = bc_picked.head(5)                                                     # head(5)는 표의 맨 위부터 5행만 잘라, 요청한 개수만 남긴다

print(top5.to_string(index=False))                                           # 행 번호 없이 5건을 출력해, 초보자가 결과를 표처럼 읽기 쉽게 한다
