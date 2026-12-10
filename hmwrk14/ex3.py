# Создайте класс Item, представляющий предмет в инвентаре 
# персонажа. 
# Каждый предмет имеет: 
# ● name — название; 
# ● weight — вес; 
# ● price — стоимость. 
# Необходимо перегрузить операторы: 
# ● + — объединяет два предмета в «набор» и возвращает 
# их общую стоимость; 
# ● < — сравнивает предметы по весу; 
# ● == — считает предметы одинаковыми, если совпадают 
# их названия; 
# ● str() — выводит предмет в удобном формате. 



class Item:
    def __init__(self, name, weight, price):
        self.name = name
        self.weight = weight
        self.price = price

    def __add__(self, other):
        return self.price + other.price

    def __lt__(self, other):
        return self.weight < other.weight

    def __eq__(self, other):
        if not isinstance(other, Item):
            return NotImplemented
        return self.name == other.name

    def __str__(self):
        return f"{self.name} (вес: {self.weight}, цена: {self.price})"


sword = Item("Меч", 5, 100)
shield = Item("Щит", 8, 150)
potion = Item("Меч", 1, 20)

print(sword + shield)
print(sword < shield)
print(shield < sword)
print(sword == potion)
print(sword == shield)
print(sword)