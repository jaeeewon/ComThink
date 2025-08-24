import math, time, copy


# ================= SERVER ===================

__TEST__ = True

SVR_USER_DATA = {
    "name": "최재원",
    "balance": 0,
    "account": [], # {bank: str, addr: str, balance: num, priority: num}[]
    "tx": [], # {from: str, to: str, amount: number, createdAt: number}[]
}

# insert mock data on dev env.
if __TEST__:
    SVR_TX_MOCK = [
        {"from": "김아리", "to": "최재원", "amount": 8282_282, "createdAt": time.time()}
    ]

    SVR_ACC_MOCK = [
        {"bank": "KEB", "addr": "334-910203-83207", "balance": 1_000_000, "priority": 0}
    ]

    SVR_USER_DATA["account"].extend(SVR_ACC_MOCK)
    SVR_USER_DATA["tx"].extend(SVR_TX_MOCK)
    SVR_USER_DATA["balance"] += 91_838_928
    print("[SERVER_SIDE]: inserted mocks")


def SVR_GETTER(key=0):
    # ignore case of "key not exists from obj"
    return copy.deepcopy(SVR_USER_DATA) if not key else copy.deepcopy(SVR_USER_DATA[key]) # deep copy

def SVR_SETTER(key=0, value=0):
    print(f"[UPDATED] key {key} updated to {value}")
    SVR_USER_DATA[key] = copy.deepcopy(value)

# ========================= CLIENT ===============================

def CLT_MY_PAY() :
    user_info = SVR_GETTER() # dont need to validate

    balance = sum(a['balance'] for a in user_info['account'])

    print(f"이름: {user_info['name']} | 잔액: {balance} | 등록 계좌: {len(user_info['account'])}개 | 보유 포인트: {user_info['balance']}")

    if (not user_info['balance']) or (not len(user_info['account'])) :
        CLT_V_PRMPT_ADD = input("1. 잔액을 충전하시겠습니까?\n2. 계좌를 등록하시겠습니까?\n3. 처음으로\n")
        if CLT_V_PRMPT_ADD == "1":
            CLT_CHARGE()
        elif CLT_V_PRMPT_ADD == "2":
            CLT_ADD_ACCOUNT()
        elif CLT_V_PRMPT_ADD != "3":
            print("올바르지 않은 키를 입력해 처음으로 돌아갑니다.")
    # end of CLT_MY_PAY > while loop

def CLT_CHARGE() :
    user_info = SVR_GETTER()

    if not len(user_info['account']):
        print("등록된 계좌가 존재하지 않으므로 ", end='')
        CLT_ADD_ACCOUNT(user_info)
        # user_info = SVR_GETTER()
    
    # ensure that user has more than one account.

    print("등록된 계좌의 목록은 아래와 같습니다.")
    print('\n'.join([f"계좌번호: {a['addr']} | 은행: {a['bank']}" for a in user_info['account']]))

    CLT_V_PRMPT_ADD_OR_USE = ""
    while True:
        CLT_V_PRMPT_ADD_OR_USE = input("기존의 계좌를 사용하려면 '기존'을, 새 계좌를 등록하려면 '등록'을 입력해주세요.")
        if (CLT_V_PRMPT_ADD_OR_USE in ["기존", "등록"]) :
            break
    
    if CLT_V_PRMPT_ADD_OR_USE == "기존" :
        CLT_V_PRMPT_USE_OLD = input(f"기존 ")


    # display accounts and prompt add | use


def CLT_private_APPEND_ACCOUNT():
    # not validate each of items are correct.
    # production env > call payment API(tosspay, NICE and et cetera) > loosen check

    while True:
        CLT_V_PRMPT_ACC = input("은행명과 계좌번호를 {은행명}|{계좌번호} 형태로 입력하세요.\n")
        divided = CLT_V_PRMPT_ACC.split('|')
        if len(divided) != 2:
            print("조건에 맞지 않으니 다시 입력해주세요.")
        else:
            return divided

# argument "user_info" is being used to manage state
def CLT_ADD_ACCOUNT(user_info=None):
    user_info = SVR_GETTER()
    
    CLT_V_ACC_APPEND = CLT_private_APPEND_ACCOUNT()
    user_info['account'] += [{"bank": CLT_V_ACC_APPEND[0], "addr": CLT_V_ACC_APPEND[1], "balance": 0, "priority": len(user_info['account'])}]
    SVR_SETTER("account", sorted(user_info['account'], key=lambda x: x["priority"])) # priority로 정렬해 저장하므로 항상 첫 번째 element의 priority가 가장 작다.
        


CLT_CMD = {
    "my_pay": CLT_MY_PAY,
    "charge": CLT_CHARGE,
    "transfer": CLT_MY_PAY,
    "apply_gift": CLT_MY_PAY,
    "exit":  CLT_MY_PAY

}

CLT_i18n = {
    "init_message": f"""*** NAVER Pay ***\n\nMENU: {"    ".join(CLT_CMD.keys())}\n"""
}

while True:
    CLT_V_CMD = input(CLT_i18n['init_message'])
    if CLT_V_CMD in CLT_CMD.keys():
        CLT_CMD[CLT_V_CMD]()
        print("작업이 종료돼 메인 화면으로 돌아갑니다.")
        print("===========================================================================")
        time.sleep(1.5)