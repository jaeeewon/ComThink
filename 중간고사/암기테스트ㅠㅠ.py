menus = [
    "1 페이 확인",
    "2 페이 충전",
    "3 페이 송금",
    "4 페이 결제",
    "5 깊카 등록",
    "6 종료",
]


MENU = {choice: line for (choice, line) in enumerate(menus, 1)}
OPTIONS = list(MENU.keys())  # 1, 2, 3, 4, 5, 6
ALERTS = ["입력값 오류", "처음으로", "잔액 부족", "기존재 계좌"]


class Account:
    def __init__(self, name: str, bank: str, num: int, balance=100_000):
        self.name = name
        self.bank = bank
        self.num = num
        self.balance = balance

    def __repr__(self):
        return "이름 {} 은행 {} 계좌 {} 잔액 {}".format(
            self.name, self.bank, self.num, self.balance
        )


class User:
    def __init(self, name: str, balance=0, point=0, accounts=None, saved_accounts=None):
        self.name = name
        self.balance = balance
        self.point = point
        self.accounts = []
        self.saved_accounts = []

    def __repr__(self):
        return "이름 {} 잔액 {} 포인트 {} 계좌 {} 송금계좌 {}".format(
            self.name, self.balance, self.point, self.accounts, self.saved_accounts
        )


rose = User("로제")
USR = [rose]
MY = USR[0]

show_info = lambda category, amount: "{}의 {}: {}".format(MY.name, category, amount)


def check_validity(choice: str, options=OPTIONS):
    if choice in ["q", "Q"]:
        return choice
    elif (choice.isdigit()) & (choice in [str(i) for i in options]):
        return int(choice)
    else:
        return 0


def from_gift_card(letter: str):
    amount = {"p": 50_000, "q": 30_000, "r": 10_000}
    return amount.get(letter, 5_000)


def is_card_valid(card_num: tuple):
    char, num1, num2, num3 = card_num
    valid = False
    if (char.isalpha()) & (len(char) == 1):
        if (num1.isdigit()) & (len(num1) == 4):
            if (num2.isdigit()) & (len(num2) == 4):
                if (num3.isdigit()) & (len(num3) == 3):
                    valid = True
    return valid


def auto_top_up(amount: int, unit=1000):
    return (((amount - MY.balance) // unit) + 1) * unit


choice = goback = 0
print(f"네페 환영, {MY.name}아")
while choice not in ["q", "Q"]:
    if not choice:
        register = False
        topup_amount = 0

        print(*menus)
        choice = input(">> ")
        choice = check_validity(choice)
        if choice == 6:
            choice = "q"

    if choice == OPTIONS[0]:
        print(MENU[choice])
        print(MY)

        if not (register & len(MY.accounts)):
            choice_1 = input(f"1 충전, 2 계좌 등록, 3 {ALERTS[1]}")
            choice_1 = check_validity(choice_1, (1, 2, 3))

            if choice_1 == 1:
                choice = OPTIONS[1]
            elif choice_1 == 2:
                choice = OPTIONS[1]
                register = True
            elif choice_1 in (3, "q", "Q"):
                choice = 0
        else:
            print(ALERTS[1])
            choice = 0

    elif choice in OPTIONS[2:4]:
        task = {3: "송금", 4: "전송"}
        print(MENU[choice])

        if goback not in OPTIONS[2:4]:  # 다시 온 게 아니면
            if choice == OPTIONS[2]:  # 즉, 전송일 떄
                print("수신인 정보 입력")
                he = input("수취인: ")
                his_bank = input("은행: ")
                his_account = input("계좌번호: ")

                to_save = input("계좌 정보 저장? y/n")
                if to_save == "y":
                    new_account = Account(he, his_bank, his_account)

                    alias = input("별명 지정? y/n")
                    if alias == "y":
                        alias = input("별명 입력 >>")
                        new_account.alias = alias
                    MY.saved_accounts.append(new_account)

            is_valid = False
            while not is_valid:
                amount = input(f"{task[choice]}할 금액 >>")
                if amount.isdigit():
                    amount = int(amount)
                    is_valid = True
                else:
                    print(ALERTS[0])

        if amount > MY.balance:
            print(ALERTS[2])
            print(show_info("잔액", MY.balance))
            topup_amount = auto_top_up(amount)
            goback = choice
            choice = OPTIONS[1]
        else:
            reconfirm = input(f"{task[choice]}할까?")
            if reconfirm == "y":
                MY.balance -= amount
                print(show_info("잔액", MY.balance))
                if choice == OPTIONS[4]:
                    MY.point += amount * 0.05
                    print(show_info("포인트", MY.point))
            choice = goback = 0

    elif choice == OPTIONS[4]:
        print(MENU[choice])
        is_valid = False
        while not is_valid:
            print("깊카 입력ㄱ")
            num1 = input("a1")
            num2 = input("n4")
            num3 = input("n4")
            num4 = input("n4")

            card_num = num1, num2, num3, num4
            if is_card_valid(card_num):
                is_valid = True
            else:
                print(ALERTS[0])
        print("카드번호 {}".format("-".join(card_num)))
        amount = from_gift_card(num1)

        reconfirm = input(f"{amount}원 충전?")

        if reconfirm == "y":
            MY.balance += amount
            print(show_info("잔액", MY.balance))
        else:
            print(ALERTS[1])
        choice = 0

    if choice == OPTIONS[1]:
        gohome = False
        while not gohome:
            if register | (not MY.accounts):
                print("계좌등록")
                bank_name = input("은행명>")
                account_num = int(input("계좌번호>"))
                new_account = Account(MY.name, bank_name, account_num)

                if new_account in MY.accounts:
                    print(ALERTS[3])
                    confirm = input("이 계좌로 진행?")
                    if confirm == "y":
                        register = False
                else:
                    MY.accounts.append(new_account)
                    register = False
                    print("계좌 등록 완")
                    if not goback:
                        choice = 0
                        gohome = True

            else:
                print(MENU[choice])

                print("1 최근 계좌 충전, 2 새 계좌 등록, 3 계좌 선택")
                choice_2 = input(">> ")
                choice_2 = check_validity(choice_2, (1, 2, 3))

                if choice_2 == 1:
                    this_account = MY.accounts[-1]
                elif choice_2 == 2:
                    print("새 계좌 등록하셈")
                    register = True
                elif choice_2 == 3:
                    account_info = [
                        f"{i}: {ac.bank}" for i, ac in enumerate(MY.accounts, 1)
                    ]
                    idx = ""
                    while idx not in [i[0] for i in account_info]:
                        idx = input(f"계좌 선택하셈: \n{account_info}")
                    this_account = MY.accounts[int(index) - 1]
                else:
                    print(ALERTS[1])
                    choice = 0
                    gohome = True

                if not register:
                    if not topup_amount:
                        topup_amount = int(input("충전할 금액을 입력해주세요> "))
                    else:
                        print("자동 충전 진행합니다.")
                    this_account.balance -= topup_amount
                    MY.balance += topup_amount
                    print(show_info("잔액", MY.balance))

                    if goback in OPTIONS[2:4]:
                        choice = goback
                    else:
                        choice = 0
                    goback = True
else:
    print("페이를 종료합니다.")
