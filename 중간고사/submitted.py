# -*- coding: utf-8 -*-
# UTF-8 encoding when using korean
from datetime import datetime
import random


user_name = "로제"
balance = 0
registered_account = None

re_send = False
activity_logs = []
points = 0
menu = "0"

while True:
	if menu == "0":
			print("\n==========네이버페이==========")
			print("1. 내 페이 확인하기")
			print("2. 잔액 충전하기")
			print("3. 송금하기")
			print("4. 결제하기")
			print("5. 기프트카드 등록하기")
			print("6. 종료하기")
			print("7. 내 활동 확인하기")
			menu = input("선택: ")
		
	if menu == "1":
			print(f"이름: {user_name}")
			print(f"잔액: {balance}원")
			print(f"등록된 계좌: {registered_account if registered_account else '없음'}")
			print(f"포인트: {points}p")

			if balance == 0 or registered_account == None:
					while True:	
							print("1. 잔액 충전하기")
							print("2. 계좌 등록하기")
							print("3. 메뉴로 돌아가기")
							choice_inside = input("선택: ")

							if choice_inside == "1":
									menu = "2"
									break
							elif choice_inside == "2":
									if registered_account:
											print("등록된 계좌가 존재합니다.")
											regi_account = input("계좌를 등록할까요? (yes/no)")

											if regi_account == "yes":
												bank_name = input("등록할 은행 이름을 입력해주세요.")
												bank_number = input("등록할 계좌 번호를 입력해주세요.")
												registered_account = f"{bank_name}. {bank_number}"
												print("계좌가 등록되었습니다.")
												activity_logs.append((datetime.now(), "계좌 등록", 0, balance, points))

									elif registered_account == None:
										bank_name = input("등록할 은행 이름을 입력해주세요.")
										bank_number = input("등록할 계좌 번호를 입력해주세요.")
										registered_account = f"{bank_name}. {bank_number}"
										saved_account = registered_account
										print("계좌가 등록되었습니다.")
										activity_logs.append((datetime.now(), "계좌 등록", 0, balance, points))
										
									elif registered_account == saved_account:
										dupl_confirm = input("동일한 계좌가 존재합니다. 계좌를 등록할까요? (yes/no)")
										if dupl_confirm == "yes":
											bank_name = input("등록할 은행 이름을 입력해주세요.")
											bank_number = input("등록할 계좌 번호를 입력해주세요.")
											registered_account = f"{bank_name}. {bank_number}"
											print("계좌가 등록되었습니다.")
											activity_logs.append((datetime.now(), "계좌 등록", 0, balance, points))
									
							elif choice_inside == "3":
									menu = "0"
									break
							menu = "0"
							break
			elif registered_account != None:
				# infinite loop
				continue

	elif menu == "2":
		amount = int(input("충전할 금액을 입력해주세요."))
		if amount < 1000:
			print("충전 금액은 1000단위 이상이어야 합니다.")
			continue
		confirm = input("정말 충전할까요? (yes/no)")
		if confirm == "yes":
			balance += amount
			print(f"잔액을 {amount}만큼 충전했습니다.")
			print(f"잔액: {balance}원")
			activity_logs.append((datetime.now(), "충전", amount, balance, points))
			if re_send:
				menu = "3"
				re_send = False
				continue
				
			menu = "0"
			continue
		else:
			print("충전을 취소했습니다.")
		menu = "0"
		continue
		
	elif menu == "3":
		amount = int(input("송금할 금액을 입력해주세요."))
		if balance < amount:
			print("잔액이 부족하므로 충전 후 다시 시도해주세요.")
			re_send = True
			menu = "2"
			continue
		bank_name = input("송금받을 사람의 은행명을 입력해주세요.")
		bank_number = input("송금받을 사람의 계좌번호를 입력해주세요.")
		save_receiver = input("송금 내역을 저장할까요? (yes/no)")
		
		if save_receiver == "yes":
			nickname = input("저장할 닉네임을 작성해주세요.")
			print(f"{nickname}에 저장되었습니다.")
		else:
			print("송금 조건을 확인하시고 다시 시도해주세요.")
			menu = "0"
			continue
		balance -= amount
		print(f"{nickname}에게 {amount}원을 송금했습니다.")
		print(f"송금 후 잔액: {balance}원")
		activity_logs.append((datetime.now(), "충전", amount, balance, points))
		menu = "0"
		continue
		
	elif menu == "4":
		amount = int(input("결제할 금액을 입력해주세요: "))
		point_earned = amount * 0.05
		if balance < amount:
			print("잔액이 부족하므로 충전 후 다시 시도해주세요.")
			menu = "0"
			continue
		print(f"결제할 금액: {amount}")
		print(f"적립될 금액: {point_earned}")
		confirm = input("정말 결제할까요?")
		if confirm == "yes":
			bonus = random.randint(1, 1000)
			print(f"네이버페이 결제 뽑기로 {bonus}p가 적립됩니다.")
			points += bonus
			balance -= amount
			points += point_earned
			print("결제가 완료됐습니다.")
			print("결제 후 잔액: {balance}")
			print("결제 후 포인트: {points}")
		else:
			print("사용자가 취소했습니다.")
			menu = "0"
			continue
			
	elif menu == "5":
		gift_cards = input("기프트카드를 입력해주세요.")
		if len(gift_cards) != 12 or not gift_cards[0].isalpha() or not gift_cards[1:].isdigit():
			print("잘못 입력하셨습니다.")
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
			
		confirm = input("정말 충전할까요? (yes/no)")
		if confirm == "yes":
			balance += charge_amount
			activity_logs.append((datetime.now(), "기프트카드 등록", amount, balance, points))
			print("충전이 완료됐습니다.")
			print(f"충전 후 잔액: {balance}원")
			menu = "0"
			continue
		else:
			print("사용자가 취소했습니다.")
			
	elif menu == "6":
		print("프로그램을 종료합니다. 감사합니다.")
		break
	
	elif menu == "7":
		print("\n=====내 활동 확인하기=====")
		print("날짜 활동 잔액 포인트잔액")
		for log in activity_logs:
			date, action, amount, bal, poi = log
			print(f"{date.strftime('%Y-%m-%d')}\t{action}\t{bal}원\t{poi}p")
		print("=====내 활동 확인하기=====\n")
		input("아무 키나 입력하면 메뉴로 돌아갑니다.")
		menu = "0"