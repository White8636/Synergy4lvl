from datetime import datetime

# Словарь для звездочек цифр
digits = {
    "0": [" *** ", "*   *", "*   *", "*   *", " *** "],
    "1": ["  *  ", " **  ", "  *  ", "  *  ", " *** "],
    "2": [" *** ", "*   *", "   * ", "  *  ", "*****"],
    "3": [" *** ", "    *", "  ** ", "    *", " *** "],
    "4": ["   * ", "  ** ", " * * ", "*****", "   * "],
    "5": ["*****", "*    ", "**** ", "    *", "**** "],
    "6": [" *** ", "*    ", "**** ", "*   *", " *** "],
    "7": ["*****", "    *", "   * ", "  *  ", " *   "],
    "8": [" *** ", "*   *", " *** ", "*   *", " *** "],
    "9": [" ****", "*   *", " ****", "    *", " *** "],
}

# Ввод данных
day = int(input("Введите день (1-31): "))
month = int(input("Введите месяц (1-12): "))
year = int(input("Введите год: "))

# День недели
def day_of_week(d, m, y):
    return datetime(y, m, d).strftime("%A")

# Високосный год
def is_leap_year(y):
    return (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0)

# Возраст
def calculate_age(d, m, y):
    today = datetime.today()
    age = today.year - y
    if (today.month, today.day) < (m, d):
        age -= 1
    return age

# Вывод даты звёздочками
def print_date_stars(d, m, y):
    date_str = f"{d:02d}{m:02d}{y}"  # Приведение к формату ддммгггг
    for i in range(5):
        line = ""
        for char in date_str:
            line += digits[char][i] + "  "
        print(line)

# Вывод
print(f"День недели: {day_of_week(day, month, year)}")
print(f"Високосный год: {'Да' if is_leap_year(year) else 'Нет'}")
print(f"Возраст: {calculate_age(day, month, year)} лет")
print("Дата рождения в формате ддммгггг (звёздочки):")
print_date_stars(day, month, year)