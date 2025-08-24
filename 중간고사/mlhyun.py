import re
import math
import datetime
import random

name = "이의현"
pay_balance = 0
my_point = 0
my_accounts = [] # 이름, 은행, 계좌번호, 잔액 순서
temp_save_account = [] # 이름, 은행이름, 계좌번호, 잔액
save_account = [0] * 5 # 별명 , 이름 , 은행이름 , 계좌번호, 잔액
save_account_count = 0
active_log = [] # 날짜 , 작업내용, 잔액, 보유 포인트

charge_log =[] # 날짜 충전 금액 , 잔액 , 메모 입력 가능
send_log = [] # 날짜, 송금 금액, 잔액, 메모 입력 가능
pay_log = [] # 날짜, 결제 금액, 잔액, 메모 입력 가능
# system
# 0 => 시작 매뉴
# 1 => 페이확인
# 2 => 계좌 등록
# 3 => 충전
# 4 => 송금하기
# 5 => 결제하기
# 6 => 기프트카드 등록하기
# 7 => 별명으로 계좌번호 조회하기
# 8 => 활동기록 조회하기
my_account_save_num = 0
next = 0
register_call = 0
return_select = False
charge_call = 0
charge_amount = 0
input_ok = False
index_of_account = 0 # 이건
save_ok = ""
received_bank_name = ""
received_account_number = ""
received_user = ""
point_amount = 0
before_option = 0
while True:
    today = str(datetime.date.today())

    if next == 0:
        start = """
        1. 내 페이 확인하기
        2. 충전하기
        3. 송금하기
        4. 결제하기
        5. 기프트카드등록하기
        6. 별명으로 계좌번호 조회하기
        7. 활동기록 조회하기
        10. 종료하기
        """
        print(start)
        while True:
            restart = False
            menu = input("원하시는 기능을 골라주세요 : ")
            if menu.isnumeric():
                menu = int(menu)
                if menu == 10: # 종료해버리기
                    print("1. 프로그램 종료 , 2. 현재 작업 종료 , 3. 이전단계 돌아가기")
                    while True:
                        exit_option = input("여기에 숫자를 입력헤주세요 : ")
                        if exit_option.isnumeric():
                            exit_option = int(exit_option)
                            if exit_option == 1:
                                print("프로그램을 종료합니다. 감사합니다.")
                                exit()
                            elif exit_option == 2:
                                print("현재 작업을 종료하고 시작으로 돌아갑니다.")
                                restart = True
                                break
                            elif exit_option == 3:
                                print("가장 최근에 실행한 기능으로 돌아갑니다.")
                                menu = before_option
                                break
                if restart == True: continue
                if 2 <= menu: # 2번 이 계좌 등록이기 때문에 하나씩 물려 준 것
                    next = menu + 1
                else:
                    next = menu
                
                print(menu)
                break
            else:
                print("숫자를 입력해 주세요")
                continue
        continue # 기능 선택후 다시 돌면서 기능 실행

    if next == 1: # 내 페이 확인하기
        before_option = 0
        print("페이 정보를 출력합니다.")
        print(f"이름 : {name}, 페이 잔액 : {pay_balance}, 보유포인트 {my_point}, 등록 계좌")
        for i in my_accounts:
            i_str = " | ".join(i)
            print(f"계좌 | {i_str}")

        if pay_balance == 0 | len(my_accounts) == 0: # 잔액이 0원 또는 등록계좌가 없는 경우
            print("잔액이 0원이거나 , 등록계좌가 존재하지않습니다.")
            print("1. 잔액을 충전하시겠습니까? 2. 계좌를 등록하시겠습니까? 3.처음으로")
            while True:
                check_menu = input("여기에 숫자를 입력해 주세요 : ")
                if check_menu.isnumeric():
                    check_menu = int(check_menu)
                    if check_menu == 1: # 1번 고르면 충전하기로 이동
                        next = 3
                        break
                    elif check_menu == 2: # 2번 고르면 계좌 등록으로 이동
                        next = 2
                        break
                    elif check_menu == 3: # 3번 고르면 처음으로 이동
                        next = 0
                        break
                else:
                    print("잘못 입력하셨습니다.")
                    continue
            if next == 1:
                next = 0
            continue # 다시 처음부터 실행 (페이 확인하기 이기 때문)
        next = 0
    elif next == 2: # 계좌 등록
        before_option = 1
        print("계좌 등록을 시작합니다.")
        while True:
            bank_name = input("은행 명을 입력해 주세요 : ")
            if re.match(r'\w+', bank_name):
                break
            else:
                print("은행 이름엔 숫자나 특수 기호가 포함 될 수 없습니다.")
                continue
        while True:
            account_number = input("계좌 번호를 입력헤 주세요 : ")
            if account_number.isnumeric():
                break
            else:
                print("계좌번호는 숫자로만 입력해 주세요")
                continue
        my_accounts.append([name, bank_name, account_number, "100000"]) # 계좌 초기값은 항상 10만원
        print("계좌 등록이 완료 되었습니다.")
        print("이름 | 은행이름 | 계좌번호 | 잔액")
        print(" | ".join(my_accounts[my_account_save_num]))
        my_account_save_num += 1
        next = register_call #  등록을 호출한 곳으로 다시 돌아기기 위해서
        register_call = 0 # 호출한 것을 다시 초기화
        active_log.append([today, "계좌 등록", pay_balance, my_point]) # 활동 기록에 저장

    elif next == 3: # 충전하기
        before_option = 2
        index_of_account = ""
        use_this_account = " "
        print("충전을 시작합니다.")
        while True:
            charge_log_ok = input("충전내역을 보시겠습니까? yes | no : ")
            if charge_log_ok == "yes":
                print("날짜 | 충전 금액 | 잔액 | 메모")
                for i in charge_log:
                    print(" | ".join(i))
                break
            elif charge_log_ok == "no":
                break
            else:
                print("잘못 입력하셨습니다.")
                continue
        print("충전을 시작합니다.")
        if len(my_accounts) == 0: #기존 계좌가 존재 하지 않는 경우
            print("등록된 계좌가 없습니다.")
            next = 2
            register_call = 3 # 나중에 다시 돌아오기 위함
            continue
        else: # 존재 하는 경우
            print("기존 계좌를 출력합니다.")
            for i in my_accounts:
                i_str = " | ".join(i)
                print(f"계좌 | {i_str}")
            while True:
                if index_of_account == "quit":
                    next = charge_call
                    break
                index_of_account = input("기존 계좌를 사용하시려면 계좌 순서 번호를(위에서부터 1), 새 계좌를 만드시려면 0을 눌러 주세요 나가시려면 quit을 입력해주세요 : ")
                if index_of_account == "quit":
                    next = charge_call
                    break
                if index_of_account.isnumeric():
                    index_of_account = int(index_of_account)
                    if index_of_account == 0: # 새 계좌를 사용하는 경우
                        next = 2 # 계좌 등록으로 이동
                        register_call = 3 # 충전하기에서 계좌 등록을 호출 했기 때문에 계좌 등록이 완료 되면 충전하기로 다시 돌아와야 함
                        break
                    else: # 기존 계좌를 사용하는 경우
                        print(my_accounts[index_of_account - 1])
                        print("이 계좌를 사용하시는게 맞나요?")
                        while True:
                            use_this_account = input("yes | no : ")
                            if use_this_account == "yes":
                                break
                            elif use_this_account == "no":
                                return_select = True # 돌아가기 설정
                                break # 계좌 사용 맞는지 여부 오류 처리 while탈출
                            else:
                                print("잘못 입력하셨습니다.")
                                continue
                        if return_select == True: # 맞다면 기존계좌 or 새 계좌 구문으로 이동
                            continue
                        else: # 계좌 확정이므로 충전 진행
                            while True: # 충전 로직 진행
                                input_ok = False
                                if charge_call == 0: # 이 말은 즉 , 충전하기 또는 송금하기에서 charge콜을 안불렀을 경우
                                    while True:
                                        charge_amount = input("얼마를 충전하시겠습니까? : ")
                                        if charge_amount.isnumeric():
                                            charge_amount = int(charge_amount)
                                            input_ok = True
                                            break
                                        else:
                                            print("숫자를 입력해 주세요")
                                            continue
                                if charge_call != 0 or input_ok == True: # 다른곳에서의 호출이 있었다면 또는 위의 로직에서 입력을 받았다면
                                    charge_amount = math.ceil(charge_amount / 1000) * 1000
                                    if charge_amount > int(my_accounts[index_of_account - 1][3]): # 계좌 잔액과 충전 금액 비교
                                        print("계좌 잔액이 부족합니다.")
                                        print("충전에 실패했습니다. 시작 메뉴로 돌아갑니다.")
                                        break
                                    else: # 충전이 가능하다면
                                        print(f"{charge_amount}원을 충전합니다.")
                                        my_accounts[index_of_account - 1][3] = str( int(my_accounts[index_of_account - 1][3]) - charge_amount)
                                        pay_balance += charge_amount
                                        print("충전이 완료 되었습니다.")
                                        while True: # 메모 저장 여부묻기
                                            charge_memo_ok = input("충전 관련 메모를 작성하시겠습니까? yes | no : ")
                                            if charge_memo_ok == "yes":
                                                memo = input("메모를 입력해주세요 취소하시려면 quit을 입력해주세요 : ")
                                                if memo == "quit":
                                                    break
                                                charge_log.append([str(today), str(charge_amount), str(pay_balance), str(memo)])
                                                print("메모 저장이 완료 되었습니다.")
                                                break

                                            elif charge_memo_ok == "no":
                                                charge_log.append([str(today), str(charge_amount),str(pay_balance)])
                                                break
                                        next = charge_call
                                        index_of_account = "quit"
                                        active_log.append([today, "충전", pay_balance, my_point]) # 활동기록에 저장
                                        break
                else:
                    print("숫자를 입력해 주세요")
                    continue
        charge_call = 0


    elif next == 4: # 송금하기
        before_option = 3
        print("송금을 시작합니다.")
        send_amount = 0
        while True:
            send_log_ok = input("송금 내역을 보시겠습니까? yes | no : ")
            if send_log_ok == "yes":
                print("날짜 | 송금 금액 | 잔액 | 메모")
                for i in send_log:
                    print(" | ".join(i))
                break
            elif send_log_ok == "no":
                break
            else:
                print("잘못 입력하셨습니다.")
                continue
        send_quit_option = False

        while True:
            received_user = ""
            if send_amount == "quit": break
            send_amount = input("송금할 금액을 입력해주세요 (취소를 원하시면 quit을 입력해 주세요) : ")
            if send_amount == "quit": # 나가면 시작 메뉴로 돌아감
                next = 0
                break
            if send_amount.isnumeric():
                send_amount = int(send_amount)
                if pay_balance < send_amount: # 만약 페이가 모자르다면
                    print("잔액이 부족합니다.")
                    charge_call = 4
                    next = 3
                    charge_amount = send_amount # 이렇게 해서 송금 금액 만큼 충전 되도록 한다.
                    break
                else:# 페이가 안 모자라면
                    while True:
                        received_bank_name = ""
                        if received_user == "return":break
                        received_user = input("송금 할 사람의 이름을 입력해 주세요 (이전으로 돌아가기를 원하시면 return 을 입력해 주세요) : ")
                        if received_user == "return":
                            quit_send_menu = True
                            break
                        if re.match(r'[a-z]+', received_user):
                            while True:
                                received_account_number = ""
                                if received_bank_name == "return": break
                                received_bank_name = input("은행을 입력해 주세요 , 이전으로 돌아가기를 원하시면 return을 입력해 주세요 : ")
                                if received_bank_name == "return": break
                                if re.match(r'[a-z]+', received_bank_name):
                                    while True:
                                        if received_account_number == "return": break
                                        received_account_number = input("계좌 번호를 입력해 주세요, 이전으로 돌아가기를 원하시면 return 을 입력해 주세요 : ")
                                        if received_account_number == "return": break
                                        if received_account_number.isnumeric():
                                            temp_save_account = [received_user, received_bank_name, received_account_number, "100000"]
                                            while True:
                                                save_ok = input("별명을 지정하여 저장하시겠습니까? yes | no : ") # 저장여부를 묻고 저장 혹은 저장하지 않고 송금하기 시행
                                                if save_ok == "yes":
                                                    nickname = input("별명을 입력해주세요 : ")
                                                    save_account[save_account_count] = [nickname, temp_save_account[0], temp_save_account[1], temp_save_account[2], temp_save_account[3]]
                                                    print("별명이 저장 되었습니다.")
                                                    print(save_account[save_account_count])
                                                    received_account_number = "return"
                                                    received_bank_name = "return"
                                                    received_user = "return"
                                                    quit_send_menu = False
                                                    save_account_count += 1  # 저장 후 다음 저장을 위해 + 1
                                                    break
                                                elif save_ok == "no":
                                                    print("저장안하고 송금합니다.")
                                                    received_account_number = "return"
                                                    received_bank_name = "return"
                                                    received_user = "return"
                                                    quit_send_menu = False
                                                    save_account_count += 1  # 저장 후 다음 저장을 위해 + 1
                                                    break
                                                else:
                                                    print("잘못 입력하셨습니다.")
                                        else:
                                            print("숫자를 입력해 주세요.")
                                else:
                                    print("은행 이름엔 숫자나 특수 기호가 포함 될 수 없습니다.")
                    while True: #여기서 이제 송금 시작
                        if quit_send_menu == True: break
                        real_send = input("정말 송금하시겠습니까? yes | no : ")
                        if real_send == "yes":
                            pay_balance -= send_amount
                            temp_save_account[3] = int(temp_save_account[3]) + send_amount#임시저장된 잔액에서 차감후 넣어줄 거임
                            if save_ok == "yes": #저장하는 거였으면 업데이트 해주기
                                save_account[save_account_count - 1][4] = int(save_account[save_account_count - 1][4]) + send_amount # 친구 계좌에 더해주기
                            print("송금하기가 완료되었습니다.")
                            print(f"내 잔액 : {pay_balance}")
                            while True: # 메모 입력 여부묻기
                                send_memo_ok = input("송금 관련 메모를 작성하시겠습니까? yes | no : ")
                                if send_memo_ok == "yes":
                                    memo = input("메모를 입력해주세요 취소하시려면 quit을 입력해주세요 : ")
                                    if memo == "quit":
                                        break
                                    send_log.append([str(today), str(send_amount), str(pay_balance), str(memo)])
                                    print("메모 저장이 완료 되었습니다.")
                                    break

                                elif send_memo_ok == "no":
                                    send_log.append([str(today), str(send_amount), str(pay_balance)])
                                    break
                            active_log.append([today, "송금 ", pay_balance, my_point]) # 활동기록에 저장
                            next = 0 # 시작화면으로 돌아가기 위함
                            send_amount = "quit"
                            break

                        elif real_send == "no":
                            print("송금을 취소하셨습니다. 시작 화면으로 돌아갑니다.")
                            next = 0
                            send_amount = "quit"
                            break

            else:
                print("숫자를 입력해 주세요")
                continue

    elif next == 5: # 결제하기
        before_option = 4
        print("결제를 시작합니다.")
        pay_amount = 0
        while True:
            pay_log_ok = input("결제 내역을 보시겠습니까? yes | no : ")
            if pay_log_ok == "yes":
                print("날짜 | 결제 금액 | 잔액 | 메모")
                for i in pay_log:
                    print(" | ".join(i))
                break
            elif pay_log_ok == "no":
                break
            else:
                print("잘못 입력하셨습니다.")
                continue
        print("결제을 시작합니다.")
        while True:
            if pay_amount == "quit":
                next = 0
                break
            while True:
                pay_amount = input("결제할 금액을 입력해주세요 : 취소하려면 quit을 입력해주세요 :")
                if pay_amount == "quit": break
                if pay_amount.isnumeric():
                    pay_amount = int(pay_amount)
                    point_amount = int(pay_amount * 0.05)
                    print(f"결제 금액 : {pay_amount}, 추가될 point : {point_amount}")
                    break
                else:
                    print("숫자를 입력해주세요")
                    continue
            if pay_amount == "quit":
                next = 0
                break
            if pay_balance < pay_amount: #잔액이 부족하면 충전하기
                charge_amount = pay_amount - pay_balance  # 부족한 돈만 충전하기
                charge_call = 5 # 충전끝나고 여기로 돌아도록 함
                next = 3
                break
            else: # 안부족하면 이제 결제 해야됨
                while True:
                    real_pay = input("정말 결제하시겠습니까? yes | no : ")
                    if real_pay == "yes": # 결제 해주면 됨
                        pay_balance -= pay_amount
                        my_point += point_amount
                        print("결제가 완료 되었습니다.")
                        print("보너스 포인트 ! 룰렛을 돌려서 100~500원의 보너스포인트가 지급됩니다.")
                        add_point =  random.randint(1, 5) * 100
                        my_point += add_point
                        print(f"추가 포인트 {add_point} 적립되셨습니다.!")
                        print(f"결제 금액 : {pay_amount}, 적립된 포인트 : {point_amount}, 보유 포인트 : {my_point}, 잔액 : {pay_balance}")
                        while True:  # 메모 입력 여부묻기
                            pay_memo_ok = input("결제 관련 메모를 작성하시겠습니까? yes | no : ")
                            if pay_memo_ok == "yes":
                                memo = input("메모를 입력해주세요 취소하시려면 quit을 입력해주세요 : ")
                                if memo == "quit":
                                    break
                                pay_log.append([str(today), str(pay_amount), str(pay_balance), str(memo)])
                                print("메모 저장이 완료 되었습니다.")
                                break

                            elif pay_memo_ok == "no":
                                pay_log.append([str(today), str(pay_amount), str(pay_balance)])
                                break

                        active_log.append([today, "결제", pay_balance, my_point]) # 활동기록 추가
                        next = 0
                        pay_amount = "quit"
                        break

                    elif real_pay == "no":
                        print("결제를 취소하셨습니다.")
                        next = 0
                        pay_amount = "quit"
                        break
                    else:
                        print("잘못 입력하셨습니다.")
                        continue
    elif next == 6:
        before_option = 5
        print("기프트 카드 등록을 시작합니다.")
        while True:
            card_code = input("기프트 카드 번호를 입력해주세요 (형식 : 알파벳-4자리-4자리-3자리) 나가시려면 quit을 입력해주세요 : ")
            if card_code == "quit":
                next = 0
                break
            if re.match(r'[a-z]-\d{4}-\d{4}-\d{3}', card_code):
                if card_code.split("-")[0] == "p":
                    print("5만원이 충전됩니다.")
                    pay_balance += 50000
                    print(f"나의 잔액 : {pay_balance}")
                    active_log.append([today, "기프트 카드 등록", pay_balance, my_point])
                    next = 0
                    break
                elif card_code.split("-")[0] == "q":
                    print("3만원이 충전됩니다")
                    pay_balance += 30000
                    print(f"나의 잔액 : {pay_balance}")
                    active_log.append([today, "기프트 카드 등록", pay_balance, my_point])
                    next = 0
                    break
                elif card_code.split("-")[0] == "r":
                    print("1만원이 충전됩니다.")
                    pay_balance += 10000
                    print(f"나의 잔액 : {pay_balance}")
                    active_log.append([today, "기프트 카드 등록", pay_balance, my_point])
                    next = 0
                    break
                else:
                    print("유효하지 않습니다.")
                    next = 0
                    break
            else:
                print("형식에 맞게 입력해주세요")

    elif next == 7: # 별명으로 계좌번호 조회하기
        before_option = 6
        print("별명들을 출력합니다. ")
        for i in save_account:
            if i == 0:
                continue
            else:
                print(i[0]) # 별명 출력
        while True:
            find_nickname = input("별명을 입력해주세요 (취소를 원하시면 quit를 입력해주세요) : ")
            if find_nickname == "quit":
                next = 0
                break
            for i in save_account:
                if i == 0:
                    continue
                else:
                    if i[0] == find_nickname:
                        print(f"별명 : {i[0]}, 이름 : {i[1]}은행 정보 : {i[2]}계좌 번호 : {i[3]}")
        next = 0
    elif next == 8: # 활동기록 조회하기
        print("활동기록 조회를 시작합니다.")
        print("날짜 | 작업내용 | 잔액 | 보유 포인트")
        for i in active_log:
            print(i)
        next = 0