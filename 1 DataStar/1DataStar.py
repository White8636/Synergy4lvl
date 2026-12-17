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

# День недели
def day_of_week(d, m, y):
    return ("понедельник", "вторник", "среда", "четверг", "пятница", "суббота", "воскресенье")[datetime(y, m, d).weekday()]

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
    groups = (f"{d:02d}", f"{m:02d}", f"{y:04d}")
    for i in range(5):
        print("    ".join("  ".join(digits[c][i] for c in group) for group in groups))

def main():
    try:
        day = int(input("Введите день (1-31): "))
        month = int(input("Введите месяц (1-12): "))
        year = int(input("Введите год: "))
        birth = datetime(year, month, day).date()
        if birth > datetime.today().date():
            raise ValueError("Дата рождения не может быть в будущем")
    except ValueError:
        print("Ошибка: введите корректную дату рождения, не позднее сегодняшнего дня.")
        return

    print(f"День недели: {day_of_week(day, month, year)}")
    print(f"Високосный год: {'Да' if is_leap_year(year) else 'Нет'}")
    print(f"Возраст: {calculate_age(day, month, year)} лет")
    print("Дата рождения в формате дд мм гггг (звёздочки):")
    print_date_stars(day, month, year)


if __name__ == "__main__":
    main()
