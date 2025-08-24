menus = ['1 내 페이', '2 충전', '3 송금', '4 결제', '5 깊카', '6 종료']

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
        return "\n이름{} 은행{} 계좌{} 잔액{}".format(self.name, self.bank, self.num, self.balance)
    

class User:
    def __init__(self, name: str, balance=0, point=0,
                 accounts=None, saved_account=None):
        self.name = name
        self.balance = balance
        self.point = point
        self.accounts = []
        self.saved_accounts = []
        
    def __repr__(self):
        return "\n이름{} 잔액{} 포인트{} 계좌{} 송금한계좌{}".format(self.name, self.balance, self.point, self.accounts, self.saved_accounts)
    
rose = User('로제')
USRS = [rose]
MY = USRS[0]

show_info = lambda category, amount: "{}의 {}: {}".format(MY.name, category, amount)

def check_validity(choice: str, options=OPTIONS):
    if choice in ['q', 'Q']:
        return choice
    elif (choice.isdigit()) & (choice in [str(i) for i in options]):
        return str(i)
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

print(f"welcome이다 {MY.name}아")

while choice not in ['q', 'Q']:
    if not choice:
        register = 0
        topup_amount = 0
        
        print(*menus)
        
        choice = input('>>')
        choice = check_validity(choice)
        
        if choice == 6:
            choice = 'q'
    
    if choice == OPTIONS[0]:
        print(MENU[choice])
        print(MY)
        
        if 