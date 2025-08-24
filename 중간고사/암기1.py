from datetime import datetime
import random

user_name = "로제"
balance = 0
registered_account = None
points = 0
activity_log = []
menu = "0"
re_send = False
while True:
    if menu == "0":
        print("\n==========네이버페이==========")
        print("1. 내 페이 확인하기")
        print("2. 충전하기")
        print("3. 송금하기")
        print("4. 결제하기")
        print("5. 기프트카드 등록하기")
        print("6. 종료")
        print("7. 나의 활동 보기")
        print("==========네이버페이==========\n")
        menu = input("메뉴를 선택하세요: ")
    if menu == "1":
        while True:
            print(f"이름: {user_name}")
            print(f"잔액: {balance}원")
            print(f"등록 계좌: {registered_account if registered_account else '없음'}")
            print(f"보유포인트: {points}p")
            if balance == 0 or registered_account == None:
                print("1. 잔액을 충전하시겠습니까?")
                print("2. 계좌를 등록하시겠습니까?")
                print("3. 처음으로")

                choice_inside = input("선택: ")
                if choice_inside == "1":
                    menu = "2"
                    break

                elif choice_inside == "2":
                    if registered_account:
                        print("등록된 계좌가 존재합니다.")
                        continue_choice = input(
                            "다른 계좌를 등록하시겠습니까? (yes/no): "
                        )

                        if continue_choice == "yes":
                            bank_name = input("은행명을 입력하세요: ")
                            account_number = input("계좌번호를 입력하세요: ")
                            registered_account = f"{bank_name}, {account_number}"
                            print("계좌가 등록되었습니다.")
                            activity_log.append(
                                (datetime.now(), "계좌 등록", 0, balance, points)
                            )

                    elif registered_account == None:
                        bank_name = input("은행명을 입력하세요: ")
                        account_number = input("계좌번호를 입력하세요: ")
                        registered_account = f"{bank_name}, {account_number}"
                        saved_account = registered_account
                        print("계좌가 등록되었습니다.")
                        activity_log.append(
                            (datetime.now(), "계좌 등록", 0, balance, points)
                        )
                    elif registered_account == saved_account:
                        continue_choice = input(
                            "동일한 계좌가 존재합니다. 다른 계좌를 등록하시겠습니까? (yes/no): "
                        )
                        if continue_choice == "yes":
                            bank_name = input("은행명을 입력하세요: ")
                            account_number = input("계좌번호를 입력하세요: ")
                            registered_account = f"{bank_name}, {account_number}"
                            print("계좌가 등록되었습니다.")
                            activity_log.append(
                                (datetime.now(), "계좌 등록", 0, balance, points)
                            )
                elif choice_inside == "3":
                    menu = "0"
                    break
                menu = "0"
                break
    elif menu == "2":
        amount = int(input("충전할 금액을 입력하세요: "))
        if amount < 1000:
            print("최소 충전 금액은 1000원단위입니다.")
            continue
        balance += amount
        print(f"{amount}원이 충전되었습니다.")
        activity_log.append((datetime.now(), "잔액 충전", amount, balance, points))
        if re_send:
            menu = "3"
            re_send = False
            continue
        menu = "0"
        continue
    elif menu == "3":
        amount = int(input("송금할 금액을 입력하세요: "))
        if balance < amount:
            print("잔액이 부족합니다. 충전 후 다시 시도해주세요.")
            menu = "2"
            re_send = True
            continue
        receiver_name = input("송금 받을 사람의 이름을 입력하세요: ")
        bank_name = input("은행명을 입력하세요: ")
        account_number = input("계좌번호를 입력하세요: ")
        save_receiver = input("해당 정보를 저장하시겠습니까? (yes/no): ")

        if save_receiver == "yes":
            nickname = input("저장할 별명을 입력하세요: ")
            print(f"'{nickname}'에 저장되었습니다.")
        else:
            print("송금 여부를 재확인해주세요.")
            menu = "0"
            continue
        balance -= amount
        print(f"{receiver_name}님에게 {amount}원을 송금했습니다.")
        print(f"잔액은 {balance}원 입니다.")
        activity_log.append((datetime.now(), "송금", amount, balance, points))
        menu = "0"
        continue
    elif menu == "4":
        amount = int(input("결제할 금액을 입력하세요: "))
        point_earned = amount * 0.05
        if balance < amount:
            print("잔액이 부족합니다. 충전 후 다시 시도해주세요.")
            menu = "2"
            continue
        print(f"결제 금액: {amount}원")
        print(f"적립된 포인트: {point_earned}p")
        bonus = random.randint(1, 1000)
        print(
            f"네이버 페이로 결제 이벤트를 진행합니다.\n보너스 포인트 {bonus}p가 추가적립됩니다."
        )
        points += bonus
        balance -= amount
        points += point_earned
        print(f"보유 포인트: {points}p")
        print(f"잔액: {balance}원")
        activity_log.append((datetime.now(), "결제", amount, balance, points))
        menu = "0"
        continue
    elif menu == "5":
        gift_cards = input("등록할 기프트카드 번호를 입력하세요: ")
        if (
            len(gift_cards) != 12
            or not gift_cards[0].isalpha()
            or not gift_cards[1:].isdigit()
        ):
            print("존재하지 않는 기프트카드 번호입니다. 다시 입력해주세요. ")
            continue
        charge_amount = 0
        if gift_cards[0] == "p":
            charge_amount = 50000
        elif gift_cards[0] == "q":
            charge_amount = 30000
        elif gift_cards[0] == "r":
            charge_amount = 10000
        else:
            charge_amount = 5000
        print(f"등록 금액: {charge_amount}원")
        confirm = input("확인하시겠습니까? (yes/no): ")
        if confirm == "yes":
            balance += charge_amount
            print("기프트카드가 등록되었습니다.")
            print(f"잔액은 {balance}원 입니다.")
            activity_log.append(
                (datetime.now(), "기프트카드 등록", charge_amount, balance, points)
            )
            menu = "0"
            continue
        else:
            print("등록이 취소되었습니다.")
    elif menu == "6":
        print("프로그램을 종료합니다. 감사합니다.")
        break
    elif menu == "7":
        print("\n==========나의 활동 보기==========")
        print("날짜 내용 잔액 보유포인트")
        for log in activity_log:
            date, action, amount, balance, points = log
            print(f"{date.strftime('%Y-%m-%d')}\t{action}\t{balance}원\t{points}p")
        print("==========나의 활동 보기==========\n")
        input("메인 메뉴로 돌아가려면 아무 키나 누르세요.")
        menu = "0"
    else:
        print("\n올바른 메뉴 번호를 입력하세요.")
        menu = "0"
        continue
