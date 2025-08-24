# pre-condition
# 1. DO NOT USE FUNCTION.

import random, time, math

user_data = {
    "name": "최재원",
    "balance": 0,
    "account": [
        # {
        #     "bank": "KEB",
        #     "addr": "334-910203-83207",
        #     "balance": 1_000_000,
        #     "priority": 0,
        # },
        # {"bank": "NH", "addr": "356-1382-6020-33", "balance": 1_000, "priority": 1},
    ],
    "note": {},
    "memo": {
        "charge": [("날짜", "메모", "충전액", "잔액")],
        "transfer": [("날짜", "메모", "송금액", "잔액")],
        "purchase": [("날짜", "메모", "구매액", "잔액")],
    },
    "log": [
        ("날짜", "작업 내용", "잔액", "보유 포인트"),
        # (1713457732.5231333, "계좌 등록", 0, 0),
    ],
}

flags = []  # stack navigator
# charge_point, add_account, transfer, purchase, apply_gift
# (function_name, ...args)

GO_BACK_KEYWORD = "BACK"
EXIT_PROC_KEYWORD = "EXIT"
OFF_KEYWORD = "OFF"
BCK_KEYWORDS = [GO_BACK_KEYWORD, EXIT_PROC_KEYWORD, OFF_KEYWORD]

while True:
    try:
        if len(flags):
            # 플래그들 처리
            while len(flags):
                # print(f"\n\n==========\nflags: {flags}\n==========\n\n")

                function_name = flags[0][0]
                args = flags[0][1:]

                if function_name == "my_pay":  # ("my_pay", )
                    balance = sum(a["balance"] for a in user_data["account"])
                    print(
                        f"이름: {user_data['name']} | 잔액: {balance} | 등록 계좌: {len(user_data['account'])}개 | 보유 포인트: {user_data['balance']}"
                    )

                    if user_data["balance"] == 0 or not len(user_data["account"]):
                        command_my_pay = ""
                        while command_my_pay not in ["1", "2", "3"] + BCK_KEYWORDS:
                            command_my_pay = input(
                                "1. 잔액 충전하기 | 2. 계좌 등록하기 | 3. 처음으로\n"
                            )

                        if command_my_pay == "1":
                            flags = [("charge_point", "", ""), ("my_pay",)]
                        elif command_my_pay == "2":
                            flags = [("add_account",), ("my_pay",)]
                        elif command_my_pay == OFF_KEYWORD:
                            1 / 0
                        else:
                            flags = []
                        continue

                elif (
                    function_name == "charge_point"
                ):  # ('charge_point', account_index, amount)
                    print("포인트를 충전합니다.")
                    CHARGE_INDEX = args[0]
                    CHARGE_AMOUNT = args[1]
                    if not len(
                        user_data["account"]
                    ):  # 계좌가 없으면 계좌를 등록하고 다시 옴
                        print("계좌 정보가 등록되지 않았으므로 ", end="")
                        flags.insert(0, ("add_account",))
                        continue
                    else:

                        if CHARGE_INDEX == "":
                            print("등록된 계좌의 목록은 아래와 같습니다.")
                            print(
                                "\n".join(
                                    [
                                        f"[{idx + 1}]: 계좌번호: {dta['addr']} | 은행: {dta['bank']} | 잔액: {dta['balance']}"
                                        for idx, dta in enumerate(user_data["account"])
                                    ]
                                )
                            )
                            # 새 계좌 등록할지 기존의 것 사용할지 물어보기
                            prompt_use_account = input(
                                "기존의 계좌를 사용하시려면 대괄호 사이의 번호를, 새 계좌를 등록하시려면 아무 키나 입력해주세요.\n"
                            )
                            if prompt_use_account in BCK_KEYWORDS:
                                # depth: 1

                                if prompt_use_account == OFF_KEYWORD:
                                    1 / 0

                                # case of transfer infinte loop
                                if len(flags) >= 2:
                                    if flags[1][0] == "transfer":
                                        flags[1] = (flags[1][0], "") + flags[1][2:]
                                    elif flags[1][0] == "purchase":
                                        flags = []
                                        continue
                                flags.pop(0)
                                continue

                            if prompt_use_account.isnumeric() and (
                                0
                                <= (int(prompt_use_account) - 1)
                                < len(user_data["account"])
                            ):
                                CHARGE_INDEX = int(prompt_use_account) - 1

                                prompt_confirm_use_account = ""

                                while (
                                    prompt_confirm_use_account not in BCK_KEYWORDS
                                    and (
                                        prompt_confirm_use_account not in ["yes", "no"]
                                    )
                                ):
                                    prompt_confirm_use_account = input(
                                        f"{user_data['account'][CHARGE_INDEX]['bank']} {user_data['account'][CHARGE_INDEX]['addr']} 계좌를 사용해 충전하시겠습니까? (yes/no)\n"
                                    )

                                if prompt_confirm_use_account == GO_BACK_KEYWORD:
                                    flags[0] = (function_name, "", "")
                                    break
                                elif prompt_confirm_use_account == EXIT_PROC_KEYWORD:
                                    flags = []
                                    break
                                elif prompt_confirm_use_account == OFF_KEYWORD:
                                    1 / 0
                            else:
                                flags.insert(0, ("add_account",))
                                continue

                        # 충전 금액 받아오기
                        if CHARGE_AMOUNT == "":
                            while CHARGE_AMOUNT not in BCK_KEYWORDS and (
                                not CHARGE_AMOUNT.isnumeric() or int(CHARGE_AMOUNT) < 1
                            ):
                                CHARGE_AMOUNT = input(
                                    "충전할 금액을 입력해주세요. (충전할 금액은 0보다 큰 정수여야 합니다.)\n"
                                )

                            if CHARGE_AMOUNT == GO_BACK_KEYWORD:
                                flags[0] = (function_name, "", "")
                                break
                            elif CHARGE_AMOUNT == EXIT_PROC_KEYWORD:
                                flags = []
                                break
                            elif CHARGE_AMOUNT == OFF_KEYWORD:
                                1 / 0
                            CHARGE_AMOUNT = int(CHARGE_AMOUNT)

                        CHARGE_AMOUNT = (
                            math.ceil(CHARGE_AMOUNT / 1000) * 1000
                        )  # 1천 단위로 충전하도록 함

                        # 충전 시작
                        target_account = user_data["account"][CHARGE_INDEX]

                        balance = [
                            a["balance"]
                            for a in user_data["account"]
                            if f"{a['bank']}|{a['addr']}"
                            == f"{target_account['bank']}|{target_account['addr']}"
                        ][0]

                        if CHARGE_AMOUNT < balance:
                            user_data["balance"] += CHARGE_AMOUNT
                            target_account[
                                "balance"
                            ] -= CHARGE_AMOUNT  # it works cuz of shallow copy
                            user_data["log"].append(
                                (
                                    time.time(),
                                    "포인트 충전",
                                    sum(a["balance"] for a in user_data["account"]),
                                    user_data["balance"],
                                )
                            )
                            print(
                                f"==NAVER Pay Point 충전 완료==\n포인트 잔액: {user_data['balance']} | 충전 계좌 잔액: {target_account['balance']}"
                            )
                        else:
                            # <계좌의 잔액은 충전할 수 없음>
                            print("선택한 계좌의 잔액이 부족해 충전에 실패했습니다.")
                            flags = []
                            continue

                elif function_name == "add_account":  # ("add_account",)
                    raw_account = ""
                    splt_account = []

                    while raw_account not in BCK_KEYWORDS and (len(splt_account) != 2):
                        raw_account = input(
                            "등록할 계좌번호를 {은행명}|{계좌번호} 형식으로 작성해주세요.\n"
                        )
                        splt_account = raw_account.split("|")

                    if raw_account in BCK_KEYWORDS:
                        if raw_account == OFF_KEYWORD:
                            1 / 0
                        # case of transfer infinte loop
                        if len(flags) >= 2 and flags[1][0] == "transfer":
                            flags[1] = (flags[1][0], "") + flags[1][2:]
                        flags.pop(0)
                        break

                    # check if typed account exists on local db
                    if len(user_data["account"]) and raw_account in [
                        "|".join(a) for a in user_data["account"]
                    ]:
                        prompt_new_account = ""
                        while prompt_new_account not in ["1", "2"]:
                            prompt_new_account = input(
                                "입력한 계좌는 이미 등록돼 있습니다.\n새 계좌를 등록하시려면 {1}을, 기존 계좌를 사용하려면 {2}를 입력해주세요.\n"
                            )

                        if prompt_new_account == "1":
                            # flags.insert(0, tuple(["add_account"]))
                            continue

                    user_data["account"].append(
                        {
                            "bank": splt_account[0],
                            "addr": splt_account[1],
                            "balance": int(random.random() * 1_000_000),
                            "priority": len(user_data["account"]),
                        }
                    )
                    user_data["log"].append(
                        (
                            time.time(),
                            "계좌 계설",
                            sum(a["balance"] for a in user_data["account"]),
                            user_data["balance"],
                        )
                    )

                    print(f"{splt_account[0]} {splt_account[1]} 계좌를 등록했습니다.")

                elif (
                    function_name == "transfer"
                ):  # ("transfer", amount, to, noteYN, note, confirm)
                    TRANSFER_AMOUNT = args[0]
                    TRANSFER_TO = args[1]
                    TRANSFER_NOTE = args[2]
                    TRANSFER_NOTE_DATA = args[3]
                    TRANSFER_CONFIRM = args[4]

                    if TRANSFER_AMOUNT == "":
                        while TRANSFER_AMOUNT not in BCK_KEYWORDS and (
                            not TRANSFER_AMOUNT.isnumeric() or int(TRANSFER_AMOUNT) < 1
                        ):
                            TRANSFER_AMOUNT = input("전송할 금액을 입력해주세요.\n")

                        if TRANSFER_AMOUNT in BCK_KEYWORDS:
                            if TRANSFER_AMOUNT == OFF_KEYWORD:
                                1 / 0
                            # depth: 1
                            flags = []
                            break

                        TRANSFER_AMOUNT = int(TRANSFER_AMOUNT)

                    if TRANSFER_AMOUNT < user_data["balance"]:
                        splt_transfer_to = TRANSFER_TO.split("|")
                        load_nick = False
                        while TRANSFER_TO not in BCK_KEYWORDS and (
                            len(splt_transfer_to) != 3 and not (load_nick)
                        ):
                            TRANSFER_TO = input(
                                "새로운 사람에게 전송을 하려면 {이름}|{은행명}|{계좌번호} 형태, 별명으로 불러오려면 별명만을 입력해주세요.\n"
                            )
                            splt_transfer_to = TRANSFER_TO.split("|")
                            load_nick = (
                                len(splt_transfer_to) == 1
                                and splt_transfer_to[0] in user_data["note"].keys()
                            )

                        if TRANSFER_TO == GO_BACK_KEYWORD:
                            # depth: 2
                            flags = [(function_name, "", "", "", "", "")]
                            break
                        elif TRANSFER_TO == EXIT_PROC_KEYWORD:
                            flags = []
                            break
                        elif TRANSFER_TO == OFF_KEYWORD:
                            1 / 0

                        if load_nick:
                            TRANSFER_TO = user_data["note"][splt_transfer_to[0]]
                            TRANSFER_NOTE = "no"
                            print("별명에서 정보를 불러왔습니다.")

                        while TRANSFER_NOTE not in BCK_KEYWORDS and (
                            TRANSFER_NOTE not in ["yes", "no"]
                        ):
                            TRANSFER_NOTE = input("별명을 저장할까요? (yes/no)\n")

                        if TRANSFER_NOTE == GO_BACK_KEYWORD:
                            flags[0] = (function_name, TRANSFER_AMOUNT, "", "", "", "")
                            break
                        elif TRANSFER_NOTE == EXIT_PROC_KEYWORD:
                            flags = []
                            break
                        elif TRANSFER_NOTE == OFF_KEYWORD:
                            1 / 0

                        TRANSFER_NOTE_DATA = (
                            input("저장할 별명을 입력해주세요.\n")
                            if TRANSFER_NOTE == "yes"
                            else ""
                        )

                        if TRANSFER_NOTE_DATA == GO_BACK_KEYWORD:
                            flags[0] = (
                                function_name,
                                TRANSFER_AMOUNT,
                                TRANSFER_TO,
                                "",
                                "",
                                "",
                            )
                            break
                        elif TRANSFER_NOTE_DATA == EXIT_PROC_KEYWORD:
                            flags = []
                            break

                        while TRANSFER_CONFIRM not in BCK_KEYWORDS and (
                            TRANSFER_CONFIRM not in ["yes", "no"]
                        ):
                            TRANSFER_CONFIRM = input(
                                f"{splt_transfer_to[0]}에게 {TRANSFER_AMOUNT}원을 전송할까요? (yes/no)\n"
                            )

                        if TRANSFER_CONFIRM == GO_BACK_KEYWORD:
                            if TRANSFER_CONFIRM == OFF_KEYWORD:
                                1 / 0

                            flags[0] = (
                                function_name,
                                TRANSFER_AMOUNT,
                                TRANSFER_TO,
                                "" if TRANSFER_NOTE == "no" else TRANSFER_NOTE,
                                "",
                                "",
                            )
                            break
                        elif TRANSFER_CONFIRM == EXIT_PROC_KEYWORD:
                            flags = []
                            break

                        if TRANSFER_CONFIRM == "no":
                            print("사용자가 취소했습니다.")
                        else:
                            user_data["balance"] -= TRANSFER_AMOUNT
                            user_data["log"].append(
                                (
                                    time.time(),
                                    "전송",
                                    sum(a["balance"] for a in user_data["account"]),
                                    user_data["balance"],
                                )
                            )
                            if TRANSFER_NOTE == "yes":
                                user_data["note"][TRANSFER_NOTE_DATA] = TRANSFER_TO
                            print("송금이 완료됐습니다.")

                    else:
                        flags = [
                            (
                                "charge_point",
                                "",
                                TRANSFER_AMOUNT - user_data["balance"],
                            ),
                            (
                                "transfer",
                                TRANSFER_AMOUNT,
                                TRANSFER_TO,
                                TRANSFER_NOTE,
                                TRANSFER_NOTE_DATA,
                                TRANSFER_CONFIRM,
                            ),
                        ]

                        continue

                elif function_name == "purchase":
                    purchase_price = args[0]
                    reward_amount = math.floor(purchase_price * 0.05)  # 내림 처리
                    print("[결제 요청]")
                    print(f"결제할 금액: {purchase_price} | 적립 예정: {reward_amount}")

                    if user_data["balance"] < purchase_price:
                        print("포인트 잔액이 부족해 충전 후 결제를 시도합니다.")
                        flags.insert(
                            0,
                            ("charge_point", "", purchase_price - user_data["balance"]),
                        )
                        continue

                    flags = []

                    confirm = ""
                    while confirm not in ["yes", "no"] + BCK_KEYWORDS:
                        confirm = input(f"{purchase_price}원을 결제할까요? (yes/no)\n")

                    if confirm == "no":
                        print("사용자가 결제를 취소했습니다.")
                        continue
                    elif confirm in BCK_KEYWORDS:
                        if confirm == OFF_KEYWORD:
                            1 / 0
                        continue

                    user_data["balance"] -= purchase_price

                    user_data["log"].append(
                        (
                            time.time(),
                            "결제",
                            sum(a["balance"] for a in user_data["account"]),
                            user_data["balance"],
                        )
                    )
                    user_data["balance"] += reward_amount

                    user_data["log"].append(
                        (
                            time.time(),
                            "결제 적립",
                            sum(a["balance"] for a in user_data["account"]),
                            user_data["balance"],
                        )
                    )

                    balance = sum(a["balance"] for a in user_data["account"])

                    print("결제가 완료됐습니다.")
                    print(
                        f"결제된 금액: {purchase_price} | 적립된 포인트: {reward_amount}"
                    )
                    print(f"보유 포인트: {user_data['balance']} | 잔액: {balance}")

                    roulette_yn = ""
                    while roulette_yn not in ["yes", "no"] + BCK_KEYWORDS:
                        roulette_yn = input(
                            f"추가 포인트 적립을 위한 룰렛을 돌리시겠습니까? (yes/no)\n"
                        )

                    if roulette_yn == "yes":
                        print("룰렛을 돌립니다.")
                        time.sleep(1)
                        roulette_amount = random.randint(
                            50, max(50, math.floor(purchase_price * 0.1))
                        )
                        print(f"룰렛 결과 {roulette_amount}포인트가 당첨됐습니다.")
                        user_data["balance"] += roulette_amount
                        user_data["log"].append(
                            (
                                time.time(),
                                "룰렛 당첨",
                                sum(a["balance"] for a in user_data["account"]),
                                user_data["balance"],
                            )
                        )
                    elif roulette_yn == OFF_KEYWORD:
                        1 / 0

                    continue

                elif function_name == "apply_gift":
                    gift_code = ""
                    while True:
                        gift_code = input("등록할 기프트 코드를 입력해주세요\n")

                        if gift_code in BCK_KEYWORDS:
                            if gift_code == OFF_KEYWORD:
                                1 / 0
                            break

                        gift_code = gift_code.lower()
                        splt_gift_code = gift_code.split("-")
                        # 정규식 사용하지 않음
                        if (
                            len(gift_code) == 15
                            and splt_gift_code[0] == gift_code[0]
                            and splt_gift_code[0] in "abcdefghijklmnopqrstuvwxyz"
                            and len(splt_gift_code[1]) == 4
                            and len(splt_gift_code[2]) == 4
                            and len(splt_gift_code[3])
                        ):
                            multiply = 1
                            if gift_code[0] == "p":
                                multiply = 10
                            elif gift_code[0] == "q":
                                multiply = 6
                            elif gift_code[0] == "r":
                                multiply = 2

                            gift_code_amount = 5_000 * multiply

                            user_data["balance"] += gift_code_amount

                            user_data["log"].append(
                                (
                                    time.time(),
                                    "기프트 카드 등록",
                                    sum(a["balance"] for a in user_data["account"]),
                                    user_data["balance"],
                                )
                            )

                            print(f"{gift_code_amount} 포인트를 충전했습니다.")
                            print(f"현재 포인트 잔액: {user_data['balance']}")
                            break
                        else:
                            print("입력한 기프트 코드가 형식에 맞지 않습니다.")

                    flags = []
                    continue

                elif function_name == "table":
                    data = args[0]
                    print(f'|{"|".join(data[0])}|')
                    for row in data[1:]:
                        print("|", end="")
                        for column in row:
                            if type(column) == float:
                                d = time.localtime(column)
                                print(
                                    f"{d.tm_year}-{str(d.tm_mon).zfill(2)}-{d.tm_mday}",
                                    end="|",
                                )
                            elif type(column) == int:
                                print(f"{column}원", end="|")
                            else:
                                print(column, end="|")
                        print()

                elif function_name == "memo_notier":
                    show_memo = ""
                    while show_memo not in ["yes", "no"] + BCK_KEYWORDS:
                        show_memo = input("메모를 보여드릴까요? (yes/no)\n")

                    if show_memo in BCK_KEYWORDS:
                        if show_memo == OFF_KEYWORD:
                            1 / 0
                        continue
                    elif show_memo == "yes":
                        flags.insert(0, ("table", user_data["memo"][args[0]]))
                        continue
                flags.pop(0)
                # print("** 첫 플래그 삭제함 **")

        else:
            command = input(
                "\n\n*** NAVER Pay ***\n1. 내 페이 확인하기 | 2. 충전하기 | 3. 송금하기\n4. 결제하기 | 5. 기프트카드 등록하기 | 6. 로그 확인\n7. 종료\n"
            )

            if command == "1":
                flags.append(("my_pay",))

            elif command == "2":
                flags.append(("charge_point", "", ""))  # 구현 완료

            elif command == "3":
                flags.append(("transfer", "", "", "", "", "", ""))

            elif command == "4":
                flags.append(("purchase", random.randint(5_000, 200_000)))

            elif command == "5":
                flags.append(("apply_gift",))

            elif command == "6":
                flags.append(("table", user_data["log"]))

            elif command in ["7", OFF_KEYWORD]:
                1 / 0

    except ZeroDivisionError:
        print("프로그램을 종료합니다. 감사합니다 :))")
        break


# transfer_9_9_9_9 이런 식으로 받게 해서 내려가면 되겠다.
# 우선 자자
