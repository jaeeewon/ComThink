class Notebook:
    def __init__(self, user, name):
        self.user = user
        self.name = name
        self.memos = []

    def append_memo(self, m):
        if len(self.memos) > 300:
            print('삽입안대영ㅋㅋ')
        else:
            self.memos.append(m)

    def remove_memo_by_ctx(str):
        bef_cnt = len(self.memos)
        self.memos = [a for a in self.memos if a.memo != str]
        aft_cnt = len(self.memos)
        rm_cnt = bef_cnt - aft-cnt
        if (rm_cnt):
            print(f'{rm_cnt}개 삭제됨')
        else:
            print(f'메모 {str}과 일치하는 메모가 없어서 삭제 안 됨')

    def remove_memo_by_index(idx):
        self.memos.pop(idx)

class Memo:
    def __init__(self, title, memo):
        self.title = title
        self.memo = memo

class User:
    def __init__(self, name):
        self.name = name

usr = User('최재원이다')
notebook = Notebook(usr, 'fancy notebook')
notebook.append_memo(Memo('title', 'memo'))