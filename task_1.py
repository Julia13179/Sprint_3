import datetime

class OnlineSalesRegisterCollector:

    def __init__(self):
        self.__name_items = []
        self.__number_items = 0
        self.__item_price = {'чипсы': 50, 'кола': 100, 'печенье': 45, 'молоко': 55, 'кефир': 70}
        self.__tax_rate = {'чипсы': 20, 'кола': 20, 'печенье': 20, 'молоко': 10, 'кефир': 10}
# задание 1
    @property
    def name_items(self):
        return self.__name_items

    @property
    def number_items(self):
        return self.__number_items
# задание 2    
    def add_item_to_cheque(self, name):
        if len(name) == 0 or len(name) > 40:
            raise ValueError("Нельзя добавить товар, если в его названии нет символов или их больше 40")

        if name not in self.__item_price:
            raise NameError("Позиция отсутствует в товарном справочнике")

        self.__name_items.append(name)
        self.__number_items += 1
# задание 3
    def delete_item_from_check(self, name: str):
        if name not in self.__name_items:
            raise NameError("Позиция отсутствует в чеке")
        self.__name_items.remove(name)
        self.__number_items -= 1
# задание 4
    def check_amount(self):
        amount = 0
        for item in self.__name_items:
            amount += self.__item_price[item]

        if self.__number_items > 10:
            amount = amount - amount * 0.1   # скидка 10%
        return int(amount)
    
# задание 5
    def twenty_percent_tax_calculation(self):
        tax_sum = 0
        for name in self.__name_items:
            if self.__tax_rate[name] == 20:
                tax_sum += self.__item_price[name]

        if self.__number_items > 10:
            tax_sum *= 0.9   # скидка 10%

        return int(tax_sum * 0.2)   # считаем 20% НДС
    
# задание 6
    def ten_percent_tax_calculation(self):
        tax_sum = 0
        for name in self.__name_items:
            if self.__tax_rate[name] == 10:
                tax_sum += self.__item_price[name]

        if self.__number_items > 10:
            tax_sum *= 0.9   # скидка 10%

        return int(tax_sum * 0.1)   # считаем 10% НДС

# задание 7
    def total_tax(self):
        return self.ten_percent_tax_calculation() + self.twenty_percent_tax_calculation()
    
# задание 8
    @staticmethod
    def get_telephone_number(telephone_number):
        try:
            num = int(telephone_number)
        except ValueError:
            raise ValueError("Необходимо ввести цифры")

        num = str(num)

        if len(num) > 10:
            raise ValueError('Необходимо ввести 10 цифр после "+7"')

        return f"+7{num}"




