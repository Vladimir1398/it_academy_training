import copy

class Warrior:
    def __init__(self):
        self._health = 30
        self.attack = 5

    @property
    def health(self):
        return self._health

    @health.setter
    def health(self, value):
        if value < 0:
            raise ValueError("Здоровье не может быть отрицательным")
        self._health = value

    @property
    def is_alive(self):
        return self._health > 0

    def take_damage(self, damage):
        self.health = max(0, self._health - damage)

    def attack_target(self, target):
        target.take_damage(self.attack)
    
    
    """С четвёртого задания"""
    
    def __add__(self, value):
        new = copy.deepcopy(self)
        new.health = self._health + value
        new.attack = self.attack + value
        return new

    def __mul__(self, value):
        new = copy.deepcopy(self)
        new.health = self._health * value
        new.attack = self.attack * value
        return new
    
    """С третьего задания"""
    
    def __str__(self):
        return f"{type(self).__name__}, HP: {self._health}, ATK: {self.attack}"

    """Чтобы было так сказать, бо не выводит строкой последний принт в 5 задании"""
    # __repr__ = __str__


class Fighter(Warrior):
    def __init__(self):
        super().__init__()
        self.attack = 7


class Mage(Warrior):
    def __init__(self):
        super().__init__()
        self.magic = 6

    def take_damage(self, damage):
        reduced = max(0, damage - self.magic)
        super().take_damage(reduced)

    def attack_target(self, target):
        damage = self.attack + self.magic if target.attack < self.magic else self.attack
        target.take_damage(damage)

    """С третьего задания"""
    
    def __str__(self):
        return f"{type(self).__name__}, HP: {self._health}, ATK: {self.attack}, MAG: {self.magic}"


class Paladin(Warrior):
    MAX_HEALTH = 50

    def __init__(self):
        super().__init__()
        self._health = self.MAX_HEALTH
        self.attack = 6

    def attack_target(self, target):
        target.take_damage(self.attack)
        heal = self.attack * 0.2
        self.health = min(self.MAX_HEALTH, self._health + heal)

def fight(unit1, unit2):
    while True:
        unit1.attack_target(unit2)
        if not unit2.is_alive:
            return True
        unit2.attack_target(unit1)
        if not unit1.is_alive:
            return False

class Army:
    def __init__(self):
        self._units = []

    def add_members(self, unit_class, count):
        for _ in range(count):
            self._units.append(unit_class())

    def __iter__(self):
        return iter(self._units)

    def __len__(self):
        return len(self._units)

    def __getitem__(self, index):
        return self._units[index]

    def __add__(self, value):
        new_army = Army()
        new_army._units = [unit + value for unit in self._units]
        return new_army

    def __mul__(self, value):
        new_army = Army()
        new_army._units = [unit * value for unit in self._units]
        return new_army
    
   
    @property
    def total_health(self):
        return sum(unit.health for unit in self._units)

    @property
    def total_attack(self):
        return sum(unit.attack for unit in self._units)

    @property
    def alive_members(self):
        return sum(1 for unit in self._units if unit.is_alive)


"""Проверка 3 задания"""
# f, m, p = Fighter(), Mage(), Paladin()
# print(f)
# print(m)
# print(p)

# print(fight(Fighter(), Mage()))
# print(fight(Paladin(), Fighter()))

"""Проверка 4 задания"""
# w = Warrior()
# print(w)
# print(w + 2)
# print(w * 2)
# print(w)

# print(Fighter() + 2)
# print(Mage() * 2)
# print(Paladin() * 2)

"""Проверка 5 задания"""

army = Army()
army.add_members(Fighter, 3)
army.add_members(Mage, 2)
army.add_members(Paladin, 1)

# for warrior in army:
#     print(warrior)

# print(len(army))
# print(army[0])
# print(army[1:3])

"""Проверка 6 задания"""

# print("--- Исходная армия ---")
# for w in army:
#     print(w)

# stronger = army + 5
# print("\n--- army + 5 ---")
# for w in stronger:
#     print(w)

# doubled = army * 2
# print("\n--- army * 2 ---")
# for w in doubled:
#     print(w)

# print("\n--- Исходная армия не изменилась ---")
# for w in army:
#     print(w)

"""Проверка 8 задания"""

# print(army.total_health)
# print(army.total_attack)
# print(army.alive_members)

# army[0].take_damage(100)
# print(army.total_health)
# print(army.alive_members)