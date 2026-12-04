# # 제곱을 나타내는 ** 연산자
# # 나머지를 반환하는 % 연산자
# # 몫만을 반환하는 // 연산자

# # hello.py
# print("Hello World")

# """
# Author : EungYong Park
# Date : 2019-05-01
# 이 프로그램은 Hello World를 출력하는 프로그램이다.
# """

# # 문자열 길이 구하기
# a = "You need Python"
# print(len(a))

# # 문자열 인덱싱
# # Pithon을 Python으로 변경하기
# a = "Pithon"
# print(a[:1] + 'y' + a[2:])

# # 문자열 포매팅 - 문자열 대입
# print("I eat %s apples." %"five")

# # 문자열 포매팅 - 2개 이상의 값 넣기
# number = 10
# day = "three"
# print("I eat %d apples. so I was sick for %s days." %(number, day))

# # 문자 정렬-왼쪽 정렬
# print("%-10sjane" % "hi")

# # 소수점 표현하기
# print("%0.4f" %3.42123434)
# print("%10.4f" %3.42123434)

# # format 함수를 사용한 포매팅
# print("I eat {0} apples". format(3))
# print("I eat {0} apples". format("five"))
# print("I eat {0} apples". format(number))
# print("I eat {0} apples. so I was sick for {1} days.". format(number, day))
# print("I eat {number} apples. so I was sick for {day} days.". format(number=10, day=3))
# # 왼쪽 정렬
# print("{0:<10}". format("hi"))
# # 오른쪽 정렬
# print("{0:>10}". format("hi"))
# # 가운데 정렬
# print("{0:^10}". format("hi"))
# # 공백 채우기
# print("{0:=^10}". format("hi"))
# print("{0:!<10}". format("hi"))
# # 소수점 표현하기
# y = 3.42134234
# print("{0:0.4f}".format(y))
# print("{0:10.4f}".format(y))
# # 문자열 표현하기
# print("{{and}}".format())

# # f문자열 포매팅
# name = '홍길동'
# age = 30
# print(f'나의 이름은 {name}입니다. 나이는 {age}입니다.')
# print(f'나의 이름은 {name}입니다. 나이는 {age+1}입니다.')

# d ={'name':'김민소', 'age': 30}
# print(f'나의 이름은 {d["name"]}입니다. 나이는 {d["age"]}입니다.')

# print(f'{"hi":<10}')
# print(f'{"hi":>10}')
# print(f'{"hi":^10}')
# y=3.42134234
# print(f'{y:0.4f}') # 소수점 4자리까지만 표현
# print(f'{y:10.4f}') # 소수점 4자리까지 + 총 10 자릿수 표현
# print(f'{{and}}')

# print(f'{"python":!^12}')
# print("{0:!^12}".format('python'))

# # 문자 개수 세기
# a = "hobby"
# print(a.count('b'))

# # 위치 알려주기
# a = "Python is the best choice"
# print(a.find('b'))
# print(a.find('-k')) #존재하지 않음

# a = "Life is too short"
# print(a.index('t'))
# print(a.index('k')) # find 함수와 달리 오류 발생

# # 문자열 삽입
# print(",".join('adcd'))
# print(",".join(['a', 'b', 'c', 'd']))

# # 소문자를 대문자로 바꾸기(upper)
# a = "ho"
# print(a.upper())

# # 대문자를 소문자로 바꾸기(lower)
# a = "HI"
# print(a.lower())

# # 공백 지우기(왼, 우, 양쪽)
# a = " hi   "
# print(a.lstrip())
# print(a.rstrip())
# print(a.strip())

# 문자열 바꾸기
# a = "Life is too short"
# print(a.replace("Life", "Your leg"))

# # 문자열 나누기
# print(a.split())
# b = "a:b:c:d"
# print(b.split(':'))

# # 리스트 자료형
# # odd = [1, 3, 5, 7, 9]

# a = []
# b = [1, 2, 3]
# c = ['Life', 'is', 'too', 'short']
# d = [1, 2, 'Life', 'is']
# e = [1, 2, ['Life', 'is']]

# print(b)
# print(b[0])
# print(b[-1])
# print(b[0]+b[2])

# a = [1, 2, 3, ['a', 'b', 'c']]
# print(a[0])
# print(a[-1])
# print(a[-1][1])
# print(a[3])

# a = [1, 2, ['a', 'b', ['Life', 'is']]]
# print(a[2][2][0])

# 리스트 슬라이싱
# a = [1, 2, 3, 4, 5]
# b = a[:2]
# c = a[2:]
# print(b)
# print(c)
# print(a[1:3])
# print(a[0:2])

# a = '12345'
# print(a[0:2])

# a = [1, 2, 3, ['a', 'b', 'c'], 4, 5]
# print(a[2:5])
# print(a[3][:2])

# # 더하기는 연달아 쓰기
# a = [1, 2, 3]
# b = [4, 5, 6]
# print(a + b)
# # 숫자와 문자열은 연산이 안됨
# # a[2]+"hi"
# print(str(a[2])+"hi")

# # 곱하기는 반복하기
# print(a*2)
# # 길이 구하기
# print(len(a))

# 값 수정하기
a = [1, 2, 3]
# a[2] = 4
# print(a)

# 값 삭제하기
# del a[1]
# print(a)
# del a[1:]
# print(a)

# 요소 추가
# a.append(4)
# print(a)
# a.append([5, 6])
# print(a)

# 리스트 정렬
# a = [1, 4, 5, 2, 3]
# a = ['a', 'c', 'b']
# a.sort()
# print(a)

# 리버스 뒤집기
# a.reverse()
# print(a)

# # index(x)는 x의 위치를 알려준다
# a = [1, 2, 3]
# print(a.index(3)) 
# print(a.index(1))

# # insert(a, b)는 a의 위치에 b를 삽입한다
# a = [1, 2, 3]
# a.insert(0, 4)
# print(a)
# a.insert(3, 5)
# print(a)

# 첫번째 나오는 수만 제거
a = [1, 2, 3, 1, 2, 3]
# a.remove(3)
# print(a)

# # 맨 마지막 요소를 출력하고 삭제
# print(a.pop())
# print(a)

# # 1번째 요소를 출력하고 삭제
# print(a.pop(1))
# print(a)

# # 요소 x의 개수 세기
# print(a.count(1))

# 리스트 확장
# a = [1, 2, 3]
# a.extend([4, 5])
# print(a)

# b = [6, 7]
# a.extend(b)
# print(a)

# 튜플 ; 값 변경 불가 <> 리스트는 생성, 삭제, 수정 가능
# t1 = (1, 2, 'a', 'b')
# del t1[0] # 'tuple' object doesn't support item deletion
# t1[0] = 'c' #'tuple' object does not support item assignment
# print(t1[0])
# print(t1[3])
# print(t1[1:])

# t2 = (3, 4)
# print(t1 + t2)
# print(t2 * 2)
# print(len(t1))

# a = (1, 2, 3)
# a = a + (4,)
# print(a)

# 딕셔너리 : 인덱싱 불가
# dic = {'name':'pay', 'phone':'0119993323', 'birth':'1118'}
# print(dic)

# a =  {1 : 'a'}
# a[2] = 'b'
# print(a)
# a['name'] = 'pey'
# print(a)
# a[3] = [1, 2, 3]
# print(a)
# del a[1] # 키가 1인 key:value 쌍 삭제
# print(a)
# print(a['name'])
# print(a[2])
# print(a[3])

# a = {1:'a', 1 :'b'}
# print(a) #중복된 키값이 들어오면 하나를 제외한 나머지 무시
# a = {[1,2] : 'hi'}
# print(a) # unhashable type: 'list' 키 값에 리스트 불가

a = {'name':'pay', 'phone':'0119993323', 'birth':'1118'}
# dict_keys([])로 출력
# print(a.keys())
# dict_items([])로 출력
# print(a.items())

# 한 줄씩 출력
# for k in a.keys():
    # print(k)

# 리스트로 출력
# print(list(a.keys()))
# print(list(a.values()))

# 키:값 모두 삭제
# a.clear()
# print(a)

# pay만 출력
# print(a.get('name'))
# print(a['name'])
# 차이점은 키값이 없을 때 get은 None을 반환
# print(a.get('foo')) # None
# print(a.get('foo', 'bar')) #foo가 키에 없으면 bar를 출력

# 있으면 true 없으면 false
# print('name' in a)
# print('email' in a)

# 집합 자료형
# s1 = set([1, 2, 3])
# print(s1)

# s2 = set("Hello")
# print(s2)
# {'H', 'l', 'e', 'o'}
# 중복 없고, 순서 없이 출력
# 딕셔너리, set은 인덱싱 불가

# # 교집합
# s1 = set([1, 2, 3, 4, 5, 6])
# s2 = set([4, 5, 6, 7, 8, 9])
# print(s1 & s2)
# print(s1.intersection(s2))

# # 합집합
# print(s1|s2)
# print(s1.union(s2))

# # 차집합
# print(s1 - s2)
# print(s1.difference(s2))
# print(s2 - s1)
# print(s2.difference(s1))

# # 값 1개 추가하기
# s1 = set([1, 2, 3])
# s1.add(4)
# print(s1)

# # 값 여러개 추가하기
# s1.update([4, 5, 6])
# print(s1)

# # 특정 값 제거하기
# s1.remove(2)
# print(s1)

# a = True
# b = False

# print(type(a))
# print(type(b))

# print(1 == 1)
# print(2 > 1)
# print(2 < 1)

# 숫자가 있을 동안 출력하고 하나씩 제거
# a = [1, 2, 3, 4]
# while a :
#     print(a.pop())

# 숫자가 없으면 거짓
# if [] :
#     print("참")
# else:
#     print("거짓")

# 숫자가 있으면 참
# if [1, 2, 3] :
#     print("참")
# else:
#     print("거짓")

# 문자열이 있으면 참 없으면 거짓
# print(bool('python'))
# print(bool(''))

# # 리스트나 값이 있으면 True이고 없거나 0이면 False
# print(bool([1, 2, 3])) #True
# print(bool([])) # False
# print(bool(0)) # False
# print(bool(3)) # True

# id(a)는 주소
# a = [1, 2, 3]
# print(id(a))
# b = a
# print(id(b)) # 두개가 똑같음
# print(a is b) # True 
# print(a == b) # True 

# a = [1, 2, 3]
# b = [1, 2, 3]
# print(a is b) # False 동일한 객체인가?
# print(a == b) # True 값이 같은가?

# a = [1, 2, 3]
# b = a
# a[1] = 4
# print(a)
# print(b)

# a = [1, 2, 3]
# b = a[:] # a의 전체 요소를 복사해서 새로운 리스트 생성
# a[1] = 4
# print(a) # [1, 4, 3]
# print(b) # a와 b는 서로 다른 객체니까 [1, 2, 3]

# from copy import copy
# a = [1, 2, 3]
# b = copy(a) # a의 내용을 복사해 새로운 리스트를 만듭니다.
# print(a)
# print(b)
# print(b is a)

# 튜플 언패킹: 아래 코드는 같은 방식
# a, b = ('python', 'life')
# (a, b) = 'python', 'life'
# a, b = 'python', 'life'
# [a, b] = ['python', 'life']
# print(a) # python
# print(b) # life

# a = 3
# b = 5
# print(a)
# print(b)
# a, b = b, a
# print(a)
# print(b)

# # 연습문제

# # 평균 점수 구하기
# a = 80
# b = 75
# c = 55
# print((a+b+c)/3)

# # 홀수 짝수 판별
# if 13 % 2 == 0:
#     print("짝수")
# else:
#     print("홀수")

# # 주민등록번호 출력
# pin = "881120-1068234"
# yyyymmdd = pin[:6]
# print(yyyymmdd)
# num = pin[7:]
# print(num)

# #주민등록번호 성별 출력
# print(pin[7])

# # replace를 통한 변경
# a = "a:b:c:d"
# b = a.replace(':','#')
# print(b)

# #리스트의 내장함수
# a = [1, 3, 5, 4, 2]
# a.sort()
# a.reverse()
# print(a)

# # 리스트를 문자열로 출력 !!join 사용!!
# a = ['Life', 'is', 'too', 'short']
# result = " ".join(a)
# print(result)

# # 튜플에 값 4 추가
# a = (1, 2, 3)
# a = a + (4, )
# print(a)

# # 딕셔너리 오류 !!딕셔너리 오류!!
# a = dict()
# # a['name'] = 'python'
# # a[('a',)] = 'python'
# # a[[1]] = 'python' #오류 : 딕셔너리 자료형이 변경할 수 없는 키여야함
# # a[250] = 'python'
# print(a)

# # 딕셔너리 a에서 'B'에 해당되는 값 추출
# a = {'A':90, 'B': 80, 'C': 70}
# result = a.pop('B')
# print(a)
# print(result)

# # 중복 숫자 제거
# a = [1, 1, 1, 2, 2, 3, 3, 3, 4, 4, 5]
# aSet = set(a)
# print(aSet) # {1, 2, 3, 4, 5} 집합자료형
# b = list(aSet) 
# print(b) # [1, 2, 3, 4, 5] 리스트자료형

# # 같은 리스트를 참조하기 때문에
# a = b = [1, 2, 3]
# a[1] = 4
# print(a)
# print(b)

# money = True
# if money:
#     print("택시를 타고 가라")
# else :
#     print("걸어가라")

# 비교 연산자
# x < y
# x > y
# x == y
# x != y
# x >= y
# x <= y

# 조건 : and, or, not
# x in 리스트, 튜플, 문자열 / x not in

# 연습문제
# pocket = ['paper', 'cellphone', 'money']
# if 'card' in pocket :
#     print("버스를 타고 가라")
# else :
#     print("걸어가라")

# if 'money' in pocket:
#     pass
# else:
#     print("카드를 꺼내라")

# pocket = ['paper', 'cellphone']
# card = False
# if 'money' in pocket:
#     print('택시를 타고 가라')
# elif card :
#     print('택시를 타고 가라')
# else :
#     print('걸어가라')

# score = 70
# if score >= 60:
#     message = "success"
# else:
#     message = "failure"

# # 조건부 표현식
# message = "success" if score >= 60 else "failure"
# print(message)

# while 문
treeHit = 0
while treeHit < 10:
    treeHit = treeHit + 1
    print("나무를 %d번 찍었습니다." %treeHit)
    if treeHit == 10:
        print("나무 넘어갑니다.")

# 챗지피티 제안
# - tree_hit : 파이썬에서 권장하는 변수명 작성 방식(snake_case).
# - += 1 : 기존 변수에 1을 더하는 복합 대입 연산자.
# - f"문자열 {변수}" : 문자열 안에 변수를 직접 삽입하는 f-string 문법.
tree_hit = 0

while tree_hit < 10:
    tree_hit += 1
    print(f"나무를 {tree_hit}번 찍었습니다.")

    if tree_hit == 10:
        print("나무 넘어갑니다.")