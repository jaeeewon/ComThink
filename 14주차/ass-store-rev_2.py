import random
from dataclasses import dataclass   

class Item:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __str__(self):
        return f'Item: {self.name}'
    
    def __repr__(self):
        return f'Item({self.name})'

# tried to refactor class under using dataclass, but i've given up since of non-existence of `Optional Type`.
class Promotion:
    def __init__(self, counted_items={}):
        self.promo_amount = 0
        self.counted_items = counted_items

    def __str__(self):
        return f'Promotion: {self.promo_amount}'
    
    def __repr__(self):
        return f'Promotion({self.promo_amount})'

class PromoPoint(Promotion):
    # inherited counted_items, promo_amount
    def __init__(self, point):
        self.point = point
    
    def exec_calc(self, total_price):
        if self.point >= 1000:
            self.promo_amount = total_price * 0.05 # 5% off from total price
        return self.promo_amount

    def __str__(self):
        return f'PromoPoint: {self.point}'
    
    def __repr__(self):
        return f'PromoPoint({self.point})'

class PromoBulk(Promotion):
    # inherited counted_items, promo_amount
    def __init__(self, counted_items):
        super().__init__(counted_items)

    def exec_calc(self):
        for i in self.counted_items.values():
            if i.get('quantity') >= 10:
                self.promo_amount += i.get('price') * i.get('quantity') * 0.1 # 10% off from specific items not less than 10
        return self.promo_amount

    def __str__(self):
        return f'PromoBulk: {self.counted_items}'
    
    def __repr__(self):
        return f'PromoBulk({self.counted_items})'

class PromoLargeOrder(Promotion):
    # inherited counted_items, promo_amount
    def __init__(self, counted_items):
        super().__init__(counted_items)

    def exec_calc(self, total_price):
        # qtts = [a['quantity'] for a in self.counted_items.values()] # misunderstood the condition provided
        item_cnt = len(self.counted_items)
        
        # if sum(qtts) >= 10:
        if item_cnt >= 10:
            self.promo_amount = total_price * 0.07 # 7% off from total price
            
        return self.promo_amount
   
    def __str__(self):
        return f'PromoLargeOrder: {self.counted_items}'
    
    def __repr__(self):
        return f'PromoLargeOrder({self.counted_items})'

@dataclass
class Customer:
    point: int = 1000

class Order(Customer):
    def __init__(self):
        self.items = []
        self.promo_calculated = False
        self.point_promo = 0
        self.bulk_promo = 0
        self.large_order_promo = 0
        self.total_price = 0
        self.counted_items = {}

    def set_mock_data(self):
        ITEMS = [Item('n100', 100), Item('5625u', 200), Item('m2 mac mini', 599),
                 Item('s24u 1t', 1659.99), Item('5600h', 229), Item('dell xps 16', 3999),
                 Item('airpods pro 2nd gen', 249), Item('airpods max', 549),  Item('a100', 20_000),
                 Item('stock of jaewon corp.', 199.99)
                ]

        temp_items = []
        for i in range(random.randint(50, 300)):
            itm = random.choice(ITEMS)
            temp_items.append(itm)
            # self.append_item(itm) # deprecated: not append each item to reduce complexity that calls `set_total_price()` and `set_counted_items()` on `self.items` updates.
        self.append_item(temp_items)

    def append_item(self, itm):
        if type(itm) == list:
            self.items.extend(itm)
        else:
            self.items.append(itm)

        # set `self.total_price`, `self.counted_items` on `self.items` updates.
        self.set_total_price()
        self.set_counted_items()

    def set_total_price(self):
        self.total_price = 0
        for i in self.items:
            self.total_price += i.price
        return self.total_price

    def set_counted_items(self):
        itms = {}
        for i in self.items:
            if i.name in itms:
                itms[i.name]['quantity'] += 1
            else:
                itms[i.name] = {'price': i.price, 'quantity': 1}
        # ex) itms: {'5625u': {'price': 200, 'quantity': 11}, 'n100': {'price': 100, 'quantity': 11}, 'hahahaha': {'price': 499, 'quantity': 16}}
        self.counted_items = itms
        return itms

    def calc_promos(self):
        promo_point = PromoPoint(self.point)
        promo_bulk = PromoBulk(self.counted_items)
        promo_large_order = PromoLargeOrder(self.counted_items)
        
        self.point_promo = promo_point.exec_calc(self.total_price)
        self.bulk_promo = promo_bulk.exec_calc()
        self.large_order_promo = promo_large_order.exec_calc(self.total_price)

        self.promo_calculated = True
        
        return {'point': self.point_promo, 'bulk': self.bulk_promo, 'large_order': self.large_order_promo}

    def execute(self):
        if not self.promo_calculated:
            self.calc_promos()

        promos = {'포인트 프로모션': self.point_promo,
                  '벌크 구매 프로모션': self.bulk_promo,
                  '대량 구매 프로모션': self.large_order_promo}
        
        max_promo = max(promos, key=promos.get) # pick most numerous key

        print('==== 장바구니 목록 ====')
        print('\n'.join([f"\'{name}\' ${data['price']} * {data['quantity']}" for name, data in self.counted_items.items()]))
        print('==== 장바구니 목록 ====')
        print(f"할인 전 총 금액: ${self.total_price:0.2f}")
        print(f"{max_promo}이(가) 가장 혜택이 많으며, 이는 ${promos[max_promo]:0.2f}의 할인을 받을 수 있습니다.") # used :0.2f to complement `floating point issue`.

        selected_promo = ''
        while selected_promo not in promos:
            print('각 항목별 할인되는 금액은 아래와 같습니다.')
            print(', '.join([f'{a}: ${int(promos[a])}' for a in promos]))
            print(', '.join(promos.keys()), '가운데 한 가지를 선택해 입력하세요.')
            selected_promo = input('> ')
        
        total_price_with_discount = self.total_price - promos[selected_promo]
        
        print(f"최종 결제 금액: ${total_price_with_discount:0.2f} ({(1 - total_price_with_discount / self.total_price) * 100:0.2f}% 할인)")

    def __str__(self):
        return f'Order: {self.total_price}'
    
    def __repr__(self):
        return f'Order({self.total_price})'
        
order = Order()
order.set_mock_data()
promo = order.calc_promos()
order.execute()

print('exit process')