# 1. 기본 셋팅
menus = [
    '1. 내 페이 확인하기',
    '2. 페이 충전하기',
    '3. 페이로 송금하기',
    '4. 페이로 결제하기',
    '5. 기프트카드 등록하기',
    '6. 종료 [q/Q]',
]
MENU = {choice: line for (choice, line) in enumerate(menus, 1)}
OPTIONS = list(MENU.keys())
ALERTS = [
    '입력이 잘못되었습니다!',
    '처음으로...',
    '잔액이 부족합니다!',
    '이미 존재하는 계좌입니다!',
]
# 2. 유저 로그인
class Account:
    def __init__(self, name: str, bank: str, num: int, balance=100_000):
        self.name = name
        self.bank = bank
        self.num = num
        self.balance = balance
        
    def __repr__(self):
        return "\n이름: {}, 은행: {}, 계좌번호: {}, 잔고: {}\n".format(
            self.name, self.bank, self.num, self.balance)
class User:
    def __init__(self, name: str, balance=0, point=0,
                 accounts=None, saved_accounts=None):
        self.name = name
        self.balance = balance
        self.point = point
        self.accounts = []
        self.saved_accounts = []
        
    def __repr__(self):
        return "\n이름: {}\n잔액: {}\n보유 포인트: {}\n연결 계좌: {}\n송금한 계좌: {}\n".format(
            self.name, self.balance, self.point, self.accounts, self.saved_accounts)
    
## 예시로 유저 등록    
rose = User('로제')
USRS = [rose]
MY = USRS[0]
# 3. 헬퍼 함수
show_info = lambda category, amount: "{} 님의 {}: {}".format(MY.name, category, amount)
def check_validity(choice: str, options=OPTIONS):
    """ 메뉴의 잘못된 입력값을 거른다 """
    if choice in ['q', 'Q']:
        return choice
    elif (choice.isdigit()) & (choice in [str(i) for i in options]):
        return int(choice)
    else:
        return 0
    
def from_gift_card(letter: str):
    """기프트카드의 금액을 설정한다 """
    amount = {'p': 50_000, 'q': 30_000, 'r': 10_000}
    return amount.get(letter, 5_000)
def is_card_valid(card_num: tuple):
    """기프트카드 유효성 검사한다 """
    char, num1, num2, num3 = card_num
    valid = False
    if (char.isalpha()) & (len(char) == 1):
        if (num1.isdigit()) & (len(num1) == 4):
            if (num2.isdigit()) & (len(num2) == 4):
                if (num3.isdigit()) & (len(num3) == 3):
                    valid = True
    return valid
def auto_top_up(amount: int, unit=1000):
    """unit 단위로 페이 자동 충전한다 """
    return (((amount - MY.balance) // unit) + 1) * unit
################################################################################
choice = goback = 0
print(f"네이버페이에 오신 것을 환영합니다, {MY.name} 님")
while choice not in ['q', 'Q']:
    # 시작화면:
    if not choice:
        register = False
        topup_amount = 0
        
        print(*menus)
        choice = input(">> ")
        choice = check_validity(choice)
        if choice == 6:
            choice = 'q'
    
    # 1. 내 페이 확인하기
    if choice == OPTIONS[0]:
        print(MENU[choice])
        print(MY)
        
        if not (MY.balance & len(MY.accounts)):
            choice_1 = input(f"1) 페이 잔액 충전 2) 계좌 등록 3) {ALERTS[1]}")
            choice_1 = check_validity(choice_1, (1, 2, 3))
            
            if choice_1 == 1:
                choice = OPTIONS[1]
            elif choice_1 == 2:
                choice = OPTIONS[1]
                register = True
            elif choice_1 in (3, 'q', 'Q'):
                choice = 0
        else:
            print(ALERTS[1])
            choice = 0
            
    # 3, 4. 송금 및 결제하기  
    elif choice in OPTIONS[2:4]:
        task = {3: '송금', 4: '결제'}
        print(MENU[choice])
        
        if goback not in OPTIONS[2:4]: 
            # 송금의 경우 계좌 정보 입력 받는다.
            if choice == OPTIONS[2]:
                print("수취인 정보를 입력하세요.")
                he = input('수취인: ')
                his_bank = input('은행: ')
                his_account = input('계좌번호: ')
                
                to_save = input("정보를 저장하시겠습니까?[y/n] ")
                if to_save == 'y':
                    new_account = Account(he, his_bank, his_account)
                    
                    # 별명 지정하기
                    alias = input("별명 지정하시겠습니까?[y/n] ")
                    if alias == 'y':
                        alias = input("별명을 입력하세요> ")
                        new_account.alias = alias
                    MY.saved_accounts.append(new_account)
                    
            # 금액 설정하기
            is_valid = False
            while not is_valid:
                amount = input(f"{task[choice]}할 금액>> ")
                if amount.isdigit():
                    amount = int(amount)
                    is_valid = True
                else:
                    print(ALERTS[0])
        
        if amount > MY.balance:
            # 충전 먼저 (자동 충전)
            print(ALERTS[2])
            print(show_info('잔액', MY.balance))
            topup_amount = auto_top_up(amount)
            goback = choice
            choice = OPTIONS[1]
        else:
            reconfirm = input(f"{task[choice]}하시겟습니까?[y/n] ")
            if reconfirm == 'y':
                MY.balance -= amount
                print(show_info('잔액', MY.balance))
                if choice == OPTIONS[3]:
                    MY.point += amount * 0.05
                    print(show_info('포인트', MY.point))
            choice = goback = 0
    
    # 5. 기프트카드 등록하기
    elif choice == OPTIONS[4]:
        print(MENU[choice])
        
        # 카드 유효 여부 확인
        is_valid = False
        while not is_valid:
            print("== 기프트카드 번호를 입력해주세요 ==")
            num1 = input('알파벳 1자리> ')
            num2 = input('숫자 4자리> ')
            num3 = input('숫자 4자리> ')
            num4 = input('숫자 3자리> ')
            
            card_num = num1, num2, num3, num4
            if is_card_valid(card_num):
                is_valid = True
            else:
                print(ALERTS[0])
            
        print('카드번호: {}'.format('-'.join(card_num)))
        amount = from_gift_card(num1)
            
        # 재확인
        reconfirm = input(f'{amount}원을 충전하시겠습니까?[y/n] ')
        if reconfirm == 'y':
            MY.balance += amount
            print(show_info('잔액', MY.balance))
        else:
            print(ALERTS[1])
        choice = 0
        
    # 충전이 선행되어야 하는 작업이 존재하므로 가장 하단에 개별로 배치
    # 2. 페이 충전하기
    if choice == OPTIONS[1]:
        gohome = False
        while not gohome:
            # 은행 계좌 등록하기
            if register | (not MY.accounts):
                print("[계좌 등록하기]")
                bank_name = input('은행명> ')
                account_num = int(input('계좌번호> '))
                new_account = Account(MY.name, bank_name, account_num)
                
                # 계좌 중복 체크하기:
                if new_account in MY.accounts:
                    print(ALERTS[3])
                    confirm = input("이 계좌로 진행하시겠습니까?[y/n] ")
                    if confirm == 'y':
                        register = False
                else:
                    MY.accounts.append(new_account)
                    register = False
                    print("계좌가 등록되었습니다.")
                    if not goback:
                        choice = 0
                        gohome = True
                
            else:
                print(MENU[choice])
                
                # 은행 계좌 선택
                print("1) 최근 계좌에서 충전 2) 새 계좌 등록 3) 계좌 선택")
                choice_2 = input('>> ')
                choice_2 = check_validity(choice_2, (1, 2, 3))
                
                if choice_2 == 1:
                    this_account = MY.accounts[-1]
                elif choice_2 == 2:
                    print('새로운 계좌를 등록하세요.')
                    register = True
                elif choice_2 == 3:
                    account_info = [f'{i}: {ac.bank}' for i, ac in enumerate(MY.accounts, 1)]
                    idx = ''
                    while idx not in [i[0] for i in account_info]:
                        idx = input(f"계좌를 선택하세요:\n{account_info}\n")
                    this_account = MY.accounts[int(idx) - 1]
                else: # q
                    print(ALERTS[1])
                    choice = 0
                    gohome = True
                
                if not register:
                    # 수동 충전
                    if not topup_amount:
                        topup_amount = int(input('충전할 금액을 입력해주세요> '))
                    else:
                        print("자동 충전 진행합니다.")
                    # 충전하기
                    this_account.balance -= topup_amount
                    MY.balance += topup_amount
                    print(show_info('잔액', MY.balance))
                    # 홈, 3번, 4번 이동 가능해야 함
                    if goback in OPTIONS[2:4]:
                        choice = goback
                    else:
                        choice = 0
                    gohome = True
                        
else:
    print("페이를 종료합니다. 이용해주셔서 감사합니다.")