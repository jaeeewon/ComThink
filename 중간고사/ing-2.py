menus = [
    '1 페이 확인',
    '2 페이 충전',
    '3 페이 송금',
    '4 페이 결제',
    '5 깊카 등록',
    '6 종료'
]

MENU = {choice: line for choice, line in enumerate(menus, 1)}

OPTIONS = list(MENU.keys())

ALERTS = ['입력값 오류', '처음으로', '잔액 부족', '기존재 계좌']

class Account:
    def __init__(self, name: str, bank: str, num: int, balance=100_000):
        self.name = name
        self.bank = bank
        self.num = num
        self.balance = balance
    
    def __repr__(self):
        return "\n이름{} 은행{} 계좌{} 잔고{}".format(self.name, self.bank, self.num, self.balance)
    
class User:
    def __init__(self, name: str, balance=0, point=0,
                 accounts=None, saved_accounts=None):
        self.name = name
        self.balance = balance
        self.point = point
        self.accounts = []
        self.saved_accounts = []

    def __repr__(self):
        return '\n이름{} 잔액{} 포인트{} 계좌{} 송금계좌{}'.format(self.name, self.balance, self.point, self.accounts, self.saved_accounts)

rose = User('로제')
USRS = [rose]
MY=  USRS[0]

show_info = lambda category, amount: "{}의 {}: {}".format(MY.name, category, amount)

def check_validity(choice: str, options=OPTIONS):
    if choice in ['q', 'Q']:
        return choice
    elif (choice.isdigit()) & (choice in [str(i) for i in options]):
        return int(choice)
    else:
        return 0
    
def from_gift_card(letter: str):
    amount = {'p': 50_000, 'q': 30_000, 'r': 10_000}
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
    return ((amount - MY.balance) // unit + 1) * unit

choice = goback = 0
print(f'네페 환영 {MY.name}')

while choice not in ['q', 'Q']:
    if not choice:
        register = False
        topup_amount = 0
        print(*menus)

        choice = input(">>")
        choice = check_validity(choice)

        if choice == 6:
            choice = 'q'

    
    if choice == OPTIONS[0]:
        print(MENU{choice})
        print(MY)

        if not (register & len(MY.accounts)):
            choice_1 = input(f'1 페이충전 2 계좌등록 3 {ALERTS[1]}')
            choice_1 = check_validity(choice_1, (1, 2, 3))

            if choice_1 == 1:
                choice = OPTIONS[1]
            elif choice_1 == 2:
                choice = OPTIONS[1]
                register = True
            elif choice in (3, 'q', 'Q'):
                choice = 0
        else:
            print(ALERTS[1])
            choice = 0
    

    elif choice in OPTIONS[2:4]:
        task = {3: '충전', 4: '결제'}
        print(MENU[choice])

        if goback not in OPTIONS[2:4]:
            if choice == OPTIONS[2]:
                print('수취인 정보 입력')
                he = input('수취인')
                his_bank = input('은행')
                his_account = input('계좌')

                to_save = input('저장? y/n')
                if to_save == 'y':
                    new_account = Account(he, his_bank, his_account)

                    alias = input('별명 지정? y/n')
                    if alias == 'y':
                        alias = input('별명 입력')
                        new_account.alias = alias
                    MY.saved_accounts.append(new_account)
            
            is_valid = False
            while not is_valid:
                amount = input(f'{task}할 금액')
                if amount.isdigit():
                    amount = int(amount)
                else:
                    print(ALERTS[0])
            
        if amount > MY.balance:
            print(ALERTS[2])
            print(show_info('잔액', MY.balance))
            topup_amount = auto_top_up(amount)
            goback = choice
            choice = OPTIONS[1]
        else:
            reconfirm = input(f'{task}ㄱ?')
            if reconfirm == 'y':
                MY.balance -= amount
                print(show_info('잔액', MY.balance))
                if choice == OPTIONS[3]:
                    MY.point += amount * 0.05
                    print(show_info('포인트', MY.point))
            choice = goback = 0
    
    elif choice == OPTIONS[4]:
        