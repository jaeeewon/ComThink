user_name = "user"
user_balance = 0
user_accoun = ""
user_point = 0
user_balance_select = 0
user_accoun_select = ""
while True:

    if user_balance >= 1: 
        pay_select = input("""
            -----------------------------------------------------
                1) 내 페이 확인하기   2) 충전하기   3) 송금하기
                
                4) 결제하기   5)기프트카드 등록하기    6) 종료
            -----------------------------------------------------
            메뉴를 선택하세요 > 
            """)
        if pay_select == '1':
            select = int(input("내 페이를 확인하시겠습니까? 확인하시려면 1을 입력해주세요."))
            if select == 1: 
                print(f"사용자 이름: {user_name}")
                print(f"잔액: {user_balance}")
                print(f"계좌: {user_accoun}")
                print(f"보유 포인트: {user_point}")
        elif pay_select == '2':
             if user_accoun == "":
                    print("계좌번호가 존재하지 않습니다, 계좌번호를 생성해주세요.")
                    bank_name = input("은행 이름을 입력해주세요:")
                    account_number = input("계좌번호를 입력해주세요:")
                    if user_accoun == f"{bank_name}, {account_number}":
                        print("동일한 계좌가 이미 등록되어 있습니다.")
                        pass
                    else:
                        user_accoun = f"{bank_name}, {account_number}"
             else:
                  charging_options = input(f"현재 가지고 있는 계좌는 {user_accoun}입니다, 새 계좌를 등록하시겠습니까?(Y or N)")
                  if charging_options == 'Y' or 'y':
                       bank_name = input("은행 이름을 입력해주세요:")
                       account_number = input("계좌번호를 입력해주세요:")
                       if user_accoun == f"{bank_name}, {account_number}":
                            print("동일한 계좌가 이미 등록되어 있습니다.")
                            pass
                       else:
                            user_accoun = f"{bank_name}, {account_number}"
                            pass
                     
        elif pay_select == '3':
                 remittance_bank = input("송금하실 은행을 입력해주세요:")
                 remittance_accoun = int(input("송금하실 계좌번호를 입력해주세요:"))
                 remittance_user = input("계좌주 이름을 입력해주세요:")
                 remittance_balance = int(input("얼마를 송금하시겠습니까?"))

                 check = input((f"{remittance_bank} {remittance_accoun}, {remittance_user}로 {remittance_balance}원을 송금하시겠습니까? (Y or 아무키)"))
                 if check == 'Y' or 'y':
                      print("송금하였습니다.")
                      user_balance -= remittance_balance
                 else:
                      print("송금을 취소하였습니다.")

        elif pay_select == '4':
             print("1")
                
    elif user_balance == 0: #잔액을 1원이상 충전하지 않는 이상은 절대 메인 화면으로 안넘어가게 설정함
            if user_accoun == "":
                 user_accoun_select = input(("계좌번호가 존재하지 않습니다, 등록하시겠습니까? (Y or 아무키)"))
                 if user_accoun_select == 'Y' or 'y':
                    bank_name = input("은행 이름을 입력해주세요:")
                    account_number = input("계좌번호를 입력해주세요:")
                    if user_accoun == f"{bank_name}, {account_number}":
                            print("동일한 계좌가 이미 등록되어 있습니다.")
                            break
                    else:
                            user_accoun = f"{bank_name}, {account_number}"
                            pass
                 elif user_accoun_select != 'y' or 'Y':
                    print("무통장으로 진행하겠습니다.")#잔액 충전해야함
            user_balance_select = input("""        
                        --------------------------------------
                            1. 잔액을 충전하시겠습니까?
                            2. 계좌를 등록하시겠습니까?
                            3. 처음으로
                        --------------------------------------
                    """)
            if user_balance_select == '1':
                 user_balance = int (input(f"현재 잔액은 {user_balance}입니다. 얼마를 충전하시겠습니까?"))
                 print(f"현재 잔액은 {user_balance}입니다.")
            elif user_balance_select == '2':
                bank_name = input("은행 이름을 입력해주세요:")
                account_number = input("계좌번호를 입력해주세요:")
                if user_accoun == f"{bank_name}, {account_number}":
                    print("동일한 계좌가 이미 등록되어 있습니다.")
                    pass
                else:
                    user_accoun = f"{bank_name}, {account_number}"
            elif user_balance_select == '3':
                 print("처음으로 돌아갑니다.")
                 break
                 

    