# 1. Создаем родительский класс (базовый шаблон)
class Transport:
    def __init__(self, name):
        self.name = name

    def description(self):
        return 'Транспорт'


# 2. Создаем дочерний класс Машина (наследуется от Transport)
class Car(Transport):
    # Переопределяем метод description специально для машин
    def description(self):
        return f"Этот транспорт - {self.name}, у него есть колеса и двигатель"


# 3. Создаем дочерний класс Самолет
class Plane(Transport):
    def description(self):
        return f"Этот транспорт - {self.name}, у него есть крылья и он высоко летает"


# 4. Создаем дочерний класс Велосипед
class Bike(Transport):
    def description(self):
        return f"Этот транспорт - {self.name}, он совсем маленький"


# Создаем конкретный объект самолета с именем 'Boeing'
plane = Plane('Boeing')
print(plane.description())
