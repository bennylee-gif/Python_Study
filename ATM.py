balance = 10000
correct_password = "0123" #실습용 비밀번호

prompt = """===== 나의 ATM =====
1. 잔액 조회
2. 입금
3. 출금
4. 종료
5. 거래 내역 조회
"""

history = []
failed_attempts = 0 # 인증횟수 제한

while failed_attempts < 3:
    input_password = input("비밀번호를 입력하세요: ")
    if correct_password != input_password :
        print("인증에 실패했습니다.")
        failed_attempts += 1
        continue
    else :
        break

if correct_password == input_password and failed_attempts < 3 :
    print("인증에 성공했습니다.")
    while True :
        print(prompt)
        
        try :
            menu = int(input("메뉴를 선택하세요: "))
            
        except ValueError :
            print("숫자를 입력해주세요")
            continue

        if menu == 1:
            print(f"현재 잔액은 {balance}원입니다.")

        elif menu == 2:
            try :
                deposit = int(input("입금할 금액: "))
            except ValueError:
                print("숫자를 입력해주세요")
                continue
            
            if deposit <= 0 :
                print("잘못된 거래 금액입니다.")
                continue
            else :
                print("입금이 완료되었습니다.")
                balance += deposit
                print(f"현재 잔액은 {balance}원입니다.")
                history.append(f"입금: {deposit}")

        elif menu == 3:
            try :
                withdrawal = int(input("출금할 금액: "))
            except ValueError:
                print("숫자를 입력해주세요")
                continue
            
            if withdrawal <= 0 :
                print("잘못된 거래 금액입니다.")
                continue
            elif balance >= withdrawal :
                print("출금이 완료되었습니다.")
                balance -= withdrawal
                print(f"현재 잔액은 {balance}원입니다.")
                history.append(f"출금: {withdrawal}")
            else :
                print("잔액이 부족합니다")
                print(f"현재 잔액은 {balance}원입니다.")

        elif menu == 4 :
            print("ATM 이용을 종료합니다.")
            break

        elif menu == 5 :
            if len(history) == 0:
                print("거래 내역이 없습니다")
            else :
                for i in history:
                    print(i)
            print(f"현재 잔액은 {balance}원입니다.")
        
        else :
            print("잘못된 메뉴입니다.")
    

else :
    print("인증에 3회 이상 실패하여 신분증을 지참하여 은행에 방문해주시기 바랍니다.")

