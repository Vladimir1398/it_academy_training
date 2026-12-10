# Есть файл users.csv: 
# name,email,phone 
# Alex,alex@example.com,+375291234567 
# Maria,maria@test.by,+375441112233 
# John,john@example,+375123 
# Anna,anna@gmail.com,+375297778899 
# Программа должна: 
# прочитать CSV; 
# проверить каждый email с помощью регулярного 
# выражения; 
# проверить телефон; 
# вывести пользователей с некорректными данными. 


import csv
import re

EMAIL_RE = re.compile(r'^[\w.+-]+@[\w-]+\.[\w.-]+$')
PHONE_RE = re.compile(r'^\+375(29|33|25|17|44)\d{7}$')

with open('hmwrk14/users.csv', encoding='utf-8') as file:
    reader = csv.DictReader(file)
    reader.fieldnames = [name.strip() for name in reader.fieldnames]

    has_errors = False
    for row in reader:
        name, email, phone = row['name'], row['email'], row['phone']
        errors = []

        if not EMAIL_RE.match(email):
            errors.append(f"email '{email}' некорректен")
        if not PHONE_RE.match(phone):
            errors.append(f"\nтелефон: '{phone}' некорректен")

        if errors:
            has_errors = True
            print(f"{name}: {'; '.join(errors)}")

if not has_errors:
    print("Все данные корректны")
