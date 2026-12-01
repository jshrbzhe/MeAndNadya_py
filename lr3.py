from random import randint


def task_1():
    fruits = {
        "яблок": 5,
        "бананов": 3,
        "апельсинов": 10,
        "арбузов": 33,
    }

    for fruit, count in fruits.items():
        print(f"За прилавком есть {count} {fruit}")

    fruits["яблок"] -= 2
    fruits["арбузов"] = 0

    for fruit, count in fruits.items():
        print(f"За прилавком осталось {count} {fruit}")


# 2 задача
def task_2():
    text = input("Введите произвольную строку: ").lower()
    result = {}
    i = 0

    while i < len(text):
        char = text[i]
        if char in result:
            result[char] += 1
        else:
            result[char] = 1
        i += 1

    print(result)


# 3 задача
def task_3():
    phone_book = {
        "Алексей": "+7 900 111-22-33",
        "Марина": "+7 900 222-33-44",
        "Иван": "+7 900 333-44-55",
    }

    while True:
        print("1 - показать все контакты")
        print("2 - добавить контакт")
        print("3 - удалить контакт")
        print("4 - выйти")
        action = input("Выберите действие: ")

        if action == "1":
            for name, phone in phone_book.items():
                print(f"{name}: {phone}")
        elif action == "2":
            name = input("Введите имя контакта: ")
            if name in phone_book:
                print("Контакт с подобным именем уже есть.")
            else:
                phone = input("Введите номер телефона: ")
                phone_book[name] = phone
                print("Контакт добавлен.")
        elif action == "3":
            name = input("Введите имя контакта: ")
            if name in phone_book:
                del phone_book[name]
                print("Контакт удалён.")
            else:
                print("Такого контакта не существует.")
        elif action == "4":
            print("Выход.")
            break
        else:
            print("Неверное действие.")


# 4 задача
def task_4():
    products = {
        "Ноутбук": {"price": 50000, "sold": 15},
        "Мышь": {"price": 1000, "sold": 45},
        "Клавиатура": {"price": 2500, "sold": 30},
        "Монитор": {"price": 30000, "sold": 8},
    }

    best_seller = ""
    max_sold = -1
    total_revenue = 0
    top_revenue_product = ""
    max_revenue = -1

    for name, data in products.items():
        revenue = data["price"] * data["sold"]
        total_revenue += revenue

        if data["sold"] > max_sold:
            max_sold = data["sold"]
            best_seller = name

        if revenue > max_revenue:
            max_revenue = revenue
            top_revenue_product = name

    print(best_seller)
    print(total_revenue)
    print(top_revenue_product)


# 5 задача
def task_5():
    statistics = {}
    words = []

    while True:
        line = input()
        if line == "":
            break
        i = 0
        while i < len(line):
            char = line[i]
            if char.isalpha() or char.isdigit():
                words.append(char)
            else:
                words.append(" ")
            i += 1

    text = "".join(words)
    word_list = text.lower().split()
    i = 0
    while i < len(word_list):
        word = word_list[i]
        if word in statistics:
            statistics[word] += 1
        else:
            statistics[word] = 1
        i += 1

    print(f"Статистика слов: {statistics}")


# 6 задача
def task_6():
    counter = {
        "Яблоки": {"max": 20, "current": 5},
        "Бананы": {"max": 20, "current": 5},
        "Апельсины": {"max": 15, "current": 3},
        "Арбузы": {"max": 10, "current": 2},
    }
    store = {
        "Яблоки": {"max": 50, "current": 20},
        "Бананы": {"max": 50, "current": 20},
        "Апельсины": {"max": 40, "current": 15},
        "Арбузы": {"max": 30, "current": 10},
    }
    price = {
        "Яблоки": {"sale_price": 12, "purchase_price": 7},
        "Бананы": {"sale_price": 10, "purchase_price": 6},
        "Апельсины": {"sale_price": 15, "purchase_price": 9},
        "Арбузы": {"sale_price": 30, "purchase_price": 18},
    }

    money = 200
    day = 1
    earned = 0
    name = input("Введите имя ларька: ")
    print(f"CRM система Ларька {name}")

    while day <= 10:
        print(f"\nДень {day}. Деньги: {money}")
        print("1 - показать товары")
        print("2 - перенести товар из-за прилавка")
        print("3 - заказать товар")
        print("4 - закончить день")
        action = input("Выберите действие: ")

        if action == "1":
            for fruit in counter:
                print(
                    f"{fruit}: прилавок {counter[fruit]['current']}/{counter[fruit]['max']}, "
                    f"склад {store[fruit]['current']}/{store[fruit]['max']}, "
                    f"продажа {price[fruit]['sale_price']}, "
                    f"закупка {price[fruit]['purchase_price']}"
                )
        elif action == "2":
            fruit = input("Название фрукта: ")
            if fruit not in counter:
                print("Такого фрукта нет.")
            else:
                quantity = int(input("Количество: "))
                available = store[fruit]["current"]
                free_space = counter[fruit]["max"] - counter[fruit]["current"]
                moved = min(quantity, available, free_space)
                if moved > 0:
                    store[fruit]["current"] -= moved
                    counter[fruit]["current"] += moved
                    print(f"Перенесено: {moved}")
                else:
                    print("Перенести товар нельзя.")
        elif action == "3":
            fruit = input("Название фрукта: ")
            if fruit not in store:
                print("Такого фрукта нет.")
            else:
                quantity = int(input("Количество: "))
                free_space = store[fruit]["max"] - store[fruit]["current"]
                quantity = min(quantity, free_space)
                cost = quantity * price[fruit]["purchase_price"]
                if quantity > 0 and cost <= money:
                    store[fruit]["current"] += quantity
                    money -= cost
                    print(f"Заказано: {quantity}. Потрачено: {cost}")
                else:
                    print("Недостаточно денег или места на складе.")
        elif action == "4":
            for fruit in counter:
                chance = randint(1, 100)
                if chance <= 35 and counter[fruit]["current"] > 0:
                    sold = randint(1, counter[fruit]["current"])
                    counter[fruit]["current"] -= sold
                    sale = sold * price[fruit]["sale_price"]
                    money += sale
                    earned += sale
                    print(f"Продано {sold} шт. {fruit.lower()} на {sale}")

            if randint(1, 100) <= 20:
                fruit = "Арбузы"
                stolen_amount = counter[fruit]["current"] * randint(50, 100) // 100
                counter[fruit]["current"] -= stolen_amount
                print(f"Ашот похитил {stolen_amount} арбузов!")

            for fruit in price:
                change = randint(-3, 3)
                price[fruit]["sale_price"] = max(1, price[fruit]["sale_price"] + change)

            if money <= 0:
                print("Деньги закончились. Бизнес закрыт.")
                break

            day += 1
        else:
            print("Неверное действие.")

    if day > 10:
        print(f"Ашота поймала полиция! Бизнес прожил 10 дней. Доход: {earned}")
    elif money > 0:
        print("Игра завершена.")


print("Выберите задачу от 1 до 6:")
choice = input()

tasks = {
    "1": task_1,
    "2": task_2,
    "3": task_3,
    "4": task_4,
    "5": task_5,
    "6": task_6,
}

if choice in tasks:
    tasks[choice]()
else:
    print("Такой задачи нет")