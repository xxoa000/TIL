import pandas as pd

""" 데이터 프레임 직접 장성하기 """

data = {
    '이름': ['홍길동', '이순신', '강감찬', '유관순'],
    '나이': [25, 33, 28, 22],
    '점수': [88,95,72,91],
    '합격여부': [True, True, False, False]
}
df = pd.DataFrame(data)
df    # 주피터 노트북에선 print() 가 생략 가능하다.

""" 파일로 저장하기 """

df.to_csv('sample.csv', encoding='utf-8-sig')   
# cp949: EUC-KR을 확장한 한글 인코딩 방식. (window 호환 좋음)
# utf-8: 일부 Excel 등에서 한글 깨짐에 좋고 max-window 호환 좋은 인코딩 방식. 교재에선 cp949 추천함

""" 파일에서 데이터 불러오기 """

df_read_test = pd.read_csv('sample.csv', encoding='utf-8-sig')
df_read_test


# 자동 생성되는 index를 제외하고 저장/불러오는 법
df.to_csv('sample_index_false.csv', index=False)
df = pd.read_csv('sample_index_false.csv')
df

""" 데이터 선택: 열 선택하기 """

# 하나의 열 선택
df['나이']    # 나이 열 전체를 선택

# 여러 열 선택하기
df[['이름', '나이']]

""" 데이터 선택 : 행 선택하기 """

# loc : label 의 l -> 레이블(이름)로 찾는다는 뜻.
#       인덱스 레이블을 기준으로 행을 선택 - 인덱스의 이름을 직접 입력. (문자 인덱스에 적합.)
#       슬라이싱 할 때, loc['A':'C'] 라고 입력하면 'C'를 포함하여 출력되는 것이 특징.

df.loc[0]

# iloc : integer 의 i -> 정수 위치로 찾는다는 뜻.
#        행의 번호를 기준으로 선택 - 정수 인덱스가 많으므로 더 효율적. (숫자 인덱스에 적합.)
#        슬라이싱 할 때, 전통적인 기준에 따라 [:n] 에서 n를 제외하고 그 앞까지만 출력됨.
df.iloc[0, 1]

# 콜론을 이용한 데이터 슬라이싱 1: 0~1번째 행 (끝 행은 미포함)

df.iloc[0:2]

# 콜론을 이용한 데이터 슬라이징 2: 전체 행의, 1~2번째 열

df.iloc[:, 1:3]

""" 조건으로 데이터 필터링하기 """

# 단일 조건 필터링
df[df['나이']>=25]
df[df['합격여부'] == False]
df[df['이름'] == '홍길동']

# 여러 값 중 하나와 일치하는 행
#   isin(): 여러 개의 값 중 하나와 일치하는 행을 조회하는 메서드
df[df['이름'].isin(['홍길동','이순신'])]

""" 데이터 결합.
    1. concat - 위아래 / 좌우로 단순 붙이기 
"""

df1 = pd.DataFrame({'이름': ['홍길동', '이순신'], '점수': [88, 95]})
df2 = pd.DataFrame({'이름': ['강감찬', '유관순'], '점수': [72, 91]})

# 행 방향으로 붙이기 (위아래, 기본값)
#   axis: 축, 0 - 기본값,행 기준으로 위아래로 결합 / 1 - 열 기준으로 좌우로 결합
result = pd.concat([df1, df2], axis=0)
result

# 인덱스 재정렬 (중복 방지)
result = pd.concat([df1, df2], axis=0, ignore_index=True)
result
