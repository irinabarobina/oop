"""Практика 4. Учебный симулятор космического корабля."""


class SpaceShip:
    def __init__(self, name, fuel, hull=100, speed=0):
        if fuel < 0 or not 0 <= hull <= 100 or speed < 0:
            raise ValueError('Некорректное состояние корабля.')
        self.name = name
        self.fuel = fuel
        self.hull = hull
        self.speed = speed

    def accelerate(self, amount):
        if amount <= 0:
            raise ValueError('Ускорение должно быть положительным.')
        if self.hull == 0:
            raise ValueError('Корабль разрушен.')
        fuel_cost = amount * 2
        if fuel_cost > self.fuel:
            raise ValueError('Недостаточно топлива.')
        self.fuel -= fuel_cost
        self.speed += amount

    def brake(self, amount):
        if amount <= 0:
            raise ValueError('Торможение должно быть положительным.')
        self.speed = max(0, self.speed - amount)

    def damage(self, amount):
        if amount < 0:
            raise ValueError('Урон не может быть отрицательным.')
        self.hull = max(0, self.hull - amount)

    def repair(self, amount):
        if amount <= 0 or self.hull == 0:
            raise ValueError('Ремонт невозможен.')
        self.hull = min(100, self.hull + amount)

    def refuel(self, amount):
        if amount <= 0:
            raise ValueError('Количество топлива должно быть положительным.')
        self.fuel += amount

    def __str__(self):
        return (f'{self.name}: топливо {self.fuel} ед., корпус {self.hull}%, '
                f'скорость {self.speed} км/с')


class CrewMember:
    def __init__(self, name, role, skills, health=100):
        if not 0 <= health <= 100:
            raise ValueError('Здоровье должно быть от 0 до 100.')
        self.name = name
        self.role = role
        self.skills = list(skills)
        self.health = health

    def injure(self, amount):
        if amount < 0:
            raise ValueError('Урон не может быть отрицательным.')
        self.health = max(0, self.health - amount)

    def heal(self, amount):
        if amount <= 0 or self.health == 0:
            raise ValueError('Лечение невозможно.')
        self.health = min(100, self.health + amount)

    def __str__(self):
        return (f'{self.name} — {self.role}, здоровье {self.health}%, '
                f'навыки: {", ".join(self.skills)}')


class Mission:
    def __init__(self, name, ship, crew, goals, resources):
        if any(value < 0 for value in resources.values()):
            raise ValueError('Ресурсы не могут быть отрицательными.')
        self.name = name
        self.ship = ship
        self.crew = list(crew)
        self.goals = list(goals)
        self.resources = dict(resources)
        self.completed_goals = []
        self.events = []

    def find_member(self, role, skill):
        return next((m for m in self.crew if m.role == role
                     and skill in m.skills and m.health > 0), None)

    def use_resource(self, name, amount):
        if amount <= 0 or self.resources.get(name, 0) < amount:
            raise ValueError(f'Недостаточно ресурса: {name}.')
        self.resources[name] -= amount

    def encounter_asteroid(self):
        self.ship.damage(25)
        pilot = self.find_member('Пилот', 'Управление')
        if pilot:
            pilot.injure(15)
        self.events.append('Встреча с астероидом: повреждение корпуса.')

    def engine_failure(self):
        self.ship.brake(5)
        self.ship.damage(10)
        self.events.append('Авария двигателя: снижение скорости и прочности.')

    def repair_ship(self):
        if not self.find_member('Инженер', 'Ремонт'):
            raise ValueError('Нет работоспособного инженера с нужным навыком.')
        if self.ship.hull == 0 or self.ship.hull == 100:
            raise ValueError('Ремонт невозможен или не требуется.')
        self.use_resource('Запчасти', 1)
        self.ship.repair(30)
        self.events.append('Инженер отремонтировал корпус.')

    def treat_member(self, member):
        if member not in self.crew or not 0 < member.health < 100:
            raise ValueError('Лечение невозможно или не требуется.')
        self.use_resource('Аптечки', 1)
        member.heal(20)
        self.events.append(f'Оказана помощь: {member.name}.')

    def refuel_ship(self, amount):
        self.use_resource('Запас топлива', amount)
        self.ship.refuel(amount)
        self.events.append('Корабль дозаправлен.')

    def complete_goal(self, goal):
        if goal not in self.goals:
            raise ValueError('Неизвестная цель.')
        if self.ship.hull == 0 or not any(m.health > 0 for m in self.crew):
            raise ValueError('Миссия не может продолжаться.')
        if goal not in self.completed_goals:
            self.completed_goals.append(goal)

    def status(self):
        if self.ship.hull == 0 or not any(m.health > 0 for m in self.crew):
            return 'Провалена'
        if all(goal in self.completed_goals for goal in self.goals):
            return 'Выполнена'
        return 'В процессе'

    def report(self):
        print(f'\nМиссия: {self.name} — {self.status()}')
        print(self.ship)
        print('Экипаж:')
        for member in self.crew:
            print(member)
        print('Ресурсы:', self.resources)
        print('Цели:')
        for goal in self.goals:
            state = 'выполнена' if goal in self.completed_goals else 'ожидает'
            print(f'  {goal}: {state}')
        print('События:')
        for event in self.events:
            print(f'  {event}')


def main():
    ship = SpaceShip('Орион', fuel=100)
    pilot = CrewMember('Анна', 'Пилот', ['Управление', 'Навигация'])
    engineer = CrewMember('Мария', 'Инженер', ['Ремонт'])
    mission = Mission('Исследование Марса', ship, [pilot, engineer],
                      ['Выйти на орбиту', 'Собрать данные'],
                      {'Запчасти': 2, 'Аптечки': 2, 'Запас топлива': 30})
    print('Начальное состояние:')
    mission.report()
    ship.accelerate(10)
    mission.complete_goal('Выйти на орбиту')
    mission.encounter_asteroid()
    mission.engine_failure()
    mission.repair_ship()
    mission.treat_member(pilot)
    mission.refuel_ship(20)
    mission.complete_goal('Собрать данные')
    print('\nИтоговое состояние:')
    mission.report()


if __name__ == '__main__':
    main()
