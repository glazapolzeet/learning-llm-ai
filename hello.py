name = input("Как тебя зовут?")
age = int(input("Сколько тебе лет?"))
print(f"Привет, {name}! Тебе {age} лет.")
years_left = 100 - age
current_year = 2026
year_100 = current_year + years_left
print(f"Тебе исполнится 100 лет в {year_100} году. Это через {years_left} лет")
