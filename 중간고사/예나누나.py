MY = {'accounts': [{'bank': '농협은행'}, {'bank': '하나은행'}, {'bank': '국민은행'}]}

[a for a in MY.accounts] # is equal to [{'bank': '농협은행'}, {'bank': '하나은행'}, {'bank': '국민은행'}]
[a.bank for a in MY.accounts] # is equal to ['농협은행', '하나은행', '국민은행']

# declare list-comprehension variable 'account_info'
account_info = [f'{i}: {acc.bank}' for i, acc in enumerate(MY.accounts, 1)] # is equal to ['1: 농협은행', '2: 하나은행', '3: 국민은행']

[i for i in account_info] # is equal to account_info

indexes = [i[0] for i in account_info] # is equal to ['1', '2', '3'] since each 0th element of '1: 농협은행', '2: 하나은행', '3: 국민은행' is '1', '2', '3'
'가나다라'[0] # is equal to '가'