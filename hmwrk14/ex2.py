# Создайте класс Employee с атрибутами name, position, salary 
# и атрибутом класса company_name = "TechCorp". 
# Метод экземпляра give_raise(self, percent) — увеличивает 
# зарплату текущего сотрудника на указанный процент. 
# Метод класса from_dict(cls, data) — принимает словарь вида 
# {"name": "Анна", "position": "Разработчик", "salary": 3000} и 
# создаёт из него объект Employee. 
# Статический метод calculate_tax(salary) — принимает сумму 
# зарплаты и возвращает размер подоходного налога 
# (например, 13% от суммы), не привязываясь к конкретному 
# человеку или компании.


class Employee:
    company_name = "TechCorp"

    def __init__(self, name, position, salary):
        self.name = name
        self.position = position
        self.salary = salary

    def give_raise(self, percent):
        self.salary *= 1 + percent / 100

    @classmethod
    def from_dict(cls, data):
        return cls(data["name"], data["position"], data["salary"])

    @staticmethod
    def calculate_tax(salary):
        return salary * 0.13


emp = Employee("Иван", "Менеджер", 2000)
emp.give_raise(10)
print(emp.salary)

emp2 = Employee.from_dict({"name": "Анна", "position": "Разработчик", "salary": 3000})
print(emp2.name, emp2.position, emp2.salary)

print(Employee.calculate_tax(3000))
print(emp2.calculate_tax(3000))
print(Employee.company_name)