from datetime import datetime
import random

user_name = "rose"
balance = 0
registered_account = None
points = 0
activity_log = []
menu = "0"
re_send = False

while True:
    if menu == "0":
        print("==네이버 페이==")
        print("1. 내 페이")
        print("2. 충전하기")
        print("3. 송금하기")
        print("4. 결제하기")
        print("5. 기프트 카드 등록하기")
        print("6. 종료하기")
        print("7. 내 활동 보기")
        print("==네이버페이==")
        menu = input("메뉴: ")

    if menu == "1":
        print(f"이름 {user_name}")
        print(f"잔액 {balance}")
        print(f"등록 계좌 {registered_account if registered_account else '없음'}")
        print(f"보유 포인트 {points}")

        if balance == 0 or registered_account == None:
            print("1. 잔액 충전")
            print("2. 계좌 등록")
            print("3. 처음으로")
            choice_inside = input("입력")

            if choice_inside == "1":
                menu = "2"
                break
            elif choice_inside == "2":
                if registered_account:
                    print("등록 계좌 존재")
                    continue_choice = input("다른 계좌를 등록할까요?")
                    if continue_choice == "yes":
                        bank = input("bank")
                        addr = input("addr")
                        registered_account = f"{bank}, {addr}"
                        print("계좌 등록 완")
                        activity_log.append(
                            (datetime.now(), "계좌 등록", 0, balance, points)
                        )
                elif registered_account == None:
                    bank = input("bnak")
                    addr = input("addr")
                    saved_account = registered_account
                    print("계좌 등록 완")
                    activity_log.append(
                        (datetime.now(), "계좌 등록", 0, balance, points)
                    )
                elif registered_account == saved_account:
                    continue_choice = input("동일 계좌 존재, 다른 계좌?")
                    if continue_choice == "yes":
                        bank = input("bank")
                        addr = input("addr")
                        registered_account = f"{bank}_{addr}"
                        print("계좌 등록 완")
                        activity_log.append(
                            (datetime.now(), "계좌 등록", 0, balance, points)
                        )

            elif choice_inside == "3":
                menu = "0"
                break
            menu = "0"
            break
        elif registered_account != None:
            continue

    elif menu == "2":
        amount = int(input("충전할 금액"))
        if amount < 1000:
            print("최소 충전 금액 1000")
            continue
        balance += amount
        print(f"{amount}원 충전됨")
        activity_log.append((datetime.now(), "잔액 충전", amount, balance, points))
        if re_send:
            menu = "3"
            re_send = False
            continue
        menu = "0"
        continue

    elif menu == "3":
        amount = int(input("송금 금액"))
        if balance < amount:
            print("잔액 부족, 충전 후 재시도하셈")
            menu = "2"
            re_send = True
            continue
        name = input("이름")
        bank = input("은행")
        addr = input("계좌")
        save_yn = input("저장?")

        if save_yn == "yes":
            nickname = input("저장할 별명 입력")
            print(f"{nickname} 저장됨")
        else:
            print("송금 여부 재확인 ㄱ")
            menu = "0"
            continue
        balance -= amount
        print(f"{name}에게 {amount} 보냄")
        print(f"잔액 {balance}")
        activity_log.append((datetime.now(), "송금", amount, balance, points))
        menu = "0"
        continue

    elif menu == "4":
        amount = int(input("결제할 금액"))
        point_earned = amount * 0.05
        if balance < amount:
            print("잔액 부족해 충전ㄱ")
            menu = "2"
            continue
        print(f"금액 {amount}")
        print(f"+포인트 {point_earned}")
        bonus = random.randint(1, 5000)
        print(f"네페 포인트 뽑기 {bonus}")
        points += bonus
        balance -= amount
        points += point_earned
        print(f"보유 보인트 {points}")
        print(f"잔액 {balance}")
        activity_log.append((datetime.now(), amount, balance, points))
        menu = "0"
        continue

    elif menu == "5":
        gift_cards = input("깊카 입력")
        if (
            len(gift_cards) != 12
            or not gift_cards[0].isalpha()
            or not gift_cards[1:].isdigit()
        ):
            print("미존재 깊카")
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

        print(f"등록 금액 {charge_amount}")

        confirm = input("확인?")

        if confirm == "yes":
            balance += charge_amount
            print("기프트 카드 등록 완")
            print(f"잔액 {balance}")
            activity_log.append(
                (datetime.now(), "기프트카드 등록", charge_amount, balance, points)
            )
            menu = "0"
            continue
        else:
            print("등록 취소됨")

    elif menu == "6":
        print("프로그램 종료")
        break

    elif menu == "7":
        print("내 활동 보기===")
        print("날짜 내용 잔액 보유 포인트")
        for log in activity_log:
            date, action, amount, balance, points = log
            print(f"{date.strftime('%Y-%m-%d')}\t{action}\t{balance}\t{points}")
        print("내 활동 보기===")
        input("메인 메뉴로 돌아가려면 아무 키나 누르세요.")
        menu = "0"

    else:
        print("올바른 메뉴 번호를 입력하세요.")
        menu = "0"
        continue
