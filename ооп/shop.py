"""Практика 3. Модель онлайн-магазина."""
from decimal import Decimal, ROUND_HALF_UP


def money(value):
    return Decimal(str(value)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)


def check_quantity(quantity):
    if type(quantity) is not int or quantity <= 0:
        raise ValueError('Количество должно быть положительным целым числом.')


class Product:
    def __init__(self, name, price, stock, category):
        if money(price) < 0 or type(stock) is not int or stock < 0:
            raise ValueError('Цена и остаток не могут быть отрицательными.')
        self.name = name
        self.price = money(price)
        self.stock = stock
        self.category = category

    def __str__(self):
        return f'{self.name} ({self.category}): {self.price} руб., на складе {self.stock} шт.'


class Customer:
    def __init__(self, name, email):
        self.name = name
        self.email = email
        self.orders = []

    def show_history(self):
        print(f'История заказов: {self.name}')
        if not self.orders:
            print('Заказов пока нет.')
        for order in self.orders:
            print(f'Заказ №{order.number}: {order.total} руб.')


class ShoppingCart:
    def __init__(self):
        self.items = {}

    def add_product(self, product, quantity=1):
        check_quantity(quantity)
        self.update_quantity(product, self.items.get(product, 0) + quantity)

    def remove_product(self, product):
        if product not in self.items:
            raise ValueError('Товара нет в корзине.')
        del self.items[product]

    def update_quantity(self, product, quantity):
        check_quantity(quantity)
        if quantity > product.stock:
            raise ValueError('Недостаточно товара на складе.')
        self.items[product] = quantity

    def show(self):
        print('Корзина:')
        for product, quantity in self.items.items():
            print(f'  {product.name}: {quantity} шт. — {product.price * quantity} руб.')
        print(f'Сумма без скидки и налога: {self.subtotal()} руб.')

    def subtotal(self):
        return sum((p.price * q for p, q in self.items.items()), Decimal('0.00'))

    def checkout(self, customer, discount=0, tax=0):
        return Order(customer, self, discount, tax)


class Order:
    next_number = 1

    def __init__(self, customer, cart, discount=0, tax=0):
        discount = Decimal(str(discount))
        tax = Decimal(str(tax))
        if not 0 <= discount <= 100 or not 0 <= tax <= 100:
            raise ValueError('Скидка и налог задаются в процентах от 0 до 100.')
        if not cart.items:
            raise ValueError('Корзина пуста.')
        # Проверяем все остатки до изменения склада.
        for product, quantity in cart.items.items():
            if quantity > product.stock:
                raise ValueError(f'Недостаточно товара: {product.name}.')
        self.number = Order.next_number
        self.customer = customer
        # Сохраняем название, цену и количество на момент покупки.
        self.items = [(p.name, p.price, q) for p, q in cart.items.items()]
        self.subtotal = cart.subtotal()
        self.discount_amount = money(self.subtotal * discount / 100)
        discounted = self.subtotal - self.discount_amount
        self.tax_amount = money(discounted * tax / 100)
        self.total = discounted + self.tax_amount
        for product, quantity in cart.items.items():
            product.stock -= quantity
        cart.items.clear()
        customer.orders.append(self)
        Order.next_number += 1

    def show(self):
        print(f'\nЗаказ №{self.number}, покупатель: {self.customer.name}')
        for name, price, quantity in self.items:
            print(f'  {name}: {quantity} шт. × {price} руб.')
        print(f'Сумма: {self.subtotal} руб.')
        print(f'Скидка: {self.discount_amount} руб.')
        print(f'Налог: {self.tax_amount} руб.')
        print(f'Итого: {self.total} руб.')


def main():
    laptop = Product('Ноутбук', 50000, 5, 'Электроника')
    mouse = Product('Мышь', 1500, 10, 'Аксессуары')
    keyboard = Product('Клавиатура', 3000, 7, 'Аксессуары')
    customer = Customer('Анна', 'anna@example.com')
    cart = ShoppingCart()
    print('Каталог:')
    for product in (laptop, mouse, keyboard):
        print(product)
    cart.add_product(laptop)
    cart.add_product(mouse)
    cart.add_product(keyboard)
    cart.update_quantity(mouse, 2)
    cart.remove_product(keyboard)
    cart.show()
    order = cart.checkout(customer, discount=10, tax=5)
    order.show()
    customer.show_history()
    print('\nОстатки после покупки:')
    print(laptop)
    print(mouse)


if __name__ == '__main__':
    main()
