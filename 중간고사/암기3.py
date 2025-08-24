from datetime import datetime

name = "로제"
balance = 0
account = None
points = 0
transactions = []
next_choice = None
return_choice = None
minimum_charge_amount = 0
while True:
    if not next_choice:
        print("\n===== 네이버 페이 메뉴 =====")
        print("1. 내 페이 확인하기")
        print("2. 충전하기")
        print("3. 송금하기")
        print("4. 결제하기")
        print("5. 기프트카드 등록하기")
        print("6. 나의 활동 보기")
        print("7. 종료")
        choice = int(input("원하는 기능을 선택하세요: "))
    else:
        choice = next_choice
        next_choice = None
        if return_choice:
            next_choice = return_choice
            return_choice = None
    if choice == 1:
        print("\n===== 내 페이 정보 =====")
        print(f"이름: {name}")
        print(f"잔액: {balance}원")
        print(f"등록 계좌: {account if account else '없음'}")
        print(f"보유 포인트: {points}p")
        if balance == 0 or not account:
            print("\n1. 잔액을 충전하시겠습니까?")
            print("2. 계좌를 등록하시겠습니까?")
            print("3. 처음으로")
            sub_choice = int(input("선택: "))
            if sub_choice == 1:
                next_choice = 2
                continue
            elif sub_choice == 2:
                bank = input("은행명을 입력하세요: ")
                account_number = input("계좌번호를 입력하세요: ")
                account = f"{bank} {account_number}"
                print("계좌가 등록되었습니다.")
            elif sub_choice == 3:
                continue
    elif choice == 2:  # 충전하기
        if not account:
            print("계좌가 등록되어 있지 않습니다.")
            bank = input("은행명을 입력하세요: ")
            account_number = input("계좌번호를 입력하세요: ")
            account = f"{bank} {account_number}"
            print("계좌가 등록되었습니다.")
        while True:
            print(f"등록 계좌: {account}")
            confirm = input("해당 계좌를 사용하겠습니까? (yes/no): ")
            if confirm.lower() != "yes":
                while True:
                    bank = input("은행명을 입력하세요: ")
                    account_number = input("계좌번호를 입력하세요: ")
                    new_account = f"{bank} {account_number}"
                    if account == new_account:
                        print("이미 동일한 계좌가 등록되어있습니다.")
                        confirm = input("다른 계좌를 등록하겠습니까? (yes/no): ")
                        if confirm.lower() == "yes":
                            continue
                    break
                print("계좌가 등록되었습니다.")
            break
        while True:
            amount = int(input("충전할 금액을 입력하세요: "))
            if amount < minimum_charge_amount:
                print(
                    f"최소 충전 금액보다 작습니다. (최소 충전 금액: {minimum_charge_amount})"
                )
                continue
            minimum_charge_amount = 0
            break
        balance += amount
        transactions.append(
            {
                "date": str(datetime.now().date()),
                "content": "잔액 충전",
                "balance": balance,
                "points": points,
            }
        )
        print(f"충전 금액: {amount}원")
        print(f"충전 후 잔액: {balance}원")
    elif choice == 3:
        amount = int(input("송금할 금액을 입력하세요: "))
        if amount > balance:
            print("잔액이 부족합니다.")
            print("잔액 충전으로 이동합니다.")
            next_choice = 2
            return_choice = 3
            minimum_charge_amount = amount - balance
            if amount - balance % 1000 > 0:
                minimum_charge_amount = int(amount - balance / 1000) * 1000 + 1000
            continue
        recipient_name = input("송금 받을 사람의 이름을 입력하세요: ")
        bank = input("은행명을 입력하세요: ")
        account_number = input("계좌번호를 입력하세요: ")
        confirm = input("송금을 진행하시겠습니까? (yes/no): ")
        if confirm.lower() == "yes":
            balance -= amount
            transactions.append(
                {
                    "date": str(datetime.now().date()),
                    "content": "송금",
                    "balance": balance,
                    "points": points,
                }
            )
            print("송금 완료 되었습니다.")
            print(f"송금 후 잔액: {balance}원")
    elif choice == 4:
        amount = int(input("결제할 금액을 입력하세요: "))
        if amount > balance:
            print("잔액이 부족합니다.")
            next_choice = 2
            continue
        confirm = input("결제를 진행하시겠습니까? (yes/no): ")
        if confirm.lower() == "yes":
            points_earned = int(amount * 0.05)
            balance -= amount
            points += points_earned
            transactions.append(
                {
                    "date": str(datetime.now().date()),
                    "content": "결제",
                    "balance": balance,
                    "points": points,
                }
            )
            print(f"결제 후 잔액: {balance}원")
            print(f"적립된 포인트: {points_earned}p, 보유 포인트: {points}p")
    elif choice == 5:
        card_number = input("기프트카드 번호를 입력하세요 (알파벳-4자리-4자리-3자리): ")
        card_prefix = card_number.split("-")[0]
        gift_amount = {"p": 50000, "q": 30000, "r": 10000}.get(
            card_prefix.lower(), 5000
        )
        confirm = input(
            f"기프트카드 금액 {gift_amount}원을 등록하시겠습니까? (yes/no): "
        )
        if confirm.lower() == "yes":
            balance += gift_amount
            transactions.append(
                {
                    "date": str(datetime.now().date()),
                    "content": "기프트카드 등록",
                    "balance": balance,
                    "points": points,
                }
            )
            print(f"기프트카드 등록 후 잔액: {balance}원")
    elif choice == 6:
        print("\n===== 활동 내역 =====")
        for transaction in transactions:
            print(
                f"{transaction['date']} - {transaction['content']} - {transaction['balance']}원 - {transaction['points']}p"
            )
    elif choice == 7:
        print("프로그램을 종료합니다. 감사합니다.")
        break
    else:
        print("잘못된 입력입니다. 다시 선택해주세요.")
