from random import randint


# 1 задача
def task_1():
    number = int(input("Введите положительное целое число: "))
    total = 0

    while number > 0:
        total += number % 10
        number //= 10

    print(total)


# 2 задача
def task_2():
    count = 0

    while True:
        number = int(input("Введите число: "))
        if number == 0:
            break
        count += 1

    print(count)


# 3 задача
def task_3():
    text = input("Введите строку: ").lower()
    normalized = ""
    index = 0

    while index < len(text):
        if not text[index].isspace():
            normalized += text[index]
        index += 1

    left = 0
    right = len(normalized) - 1
    is_palindrome = True

    while left < right:
        if normalized[left] != normalized[right]:
            is_palindrome = False
            break
        left += 1
        right -= 1

    if is_palindrome:
        print("Да, это палиндром")
    else:
        print("Нет, это не палиндром")


# 4 задача
def task_4():
    random_number = randint(1, 100)

    while True:
        guess = int(input("Введите число от 1 до 100: "))
        if guess > random_number:
            print("Меньше")
        elif guess < random_number:
            print("Больше")
        else:
            print("Угадал!")
            break


# 5 задача
def task_5():
    text = input("Введите строку: ")
    vowels = "аеёиоуыэюяaeiou"
    result = ""
    index = 0

    while index < len(text):
        if text[index].lower() not in vowels:
            result += text[index]
        index += 1

    print(result)


# 6 задача
def task_6():
    symbol = input("Символ: ")
    height = int(input("Высота: "))
    width = int(input("Ширина: "))
    row = 0

    while row < height:
        column = 0
        line = ""
        while column < width:
            line += symbol
            column += 1
        print(line)
        row += 1


# 7 задача
def task_7():
    symbol = input("Символ: ")
    height = int(input("Высота: "))
    width = int(input("Ширина: "))
    row = 0

    while row < height:
        column = 0
        line = ""
        while column < width:
            if row == 0 or row == height - 1 or column == 0 or column == width - 1:
                line += symbol
            else:
                line += " "
            column += 1
        print(line)
        row += 1


print("Выберите задачу от 1 до 7:")
choice = input()

tasks = {
    "1": task_1,
    "2": task_2,
    "3": task_3,
    "4": task_4,
    "5": task_5,
    "6": task_6,
    "7": task_7,
}

if choice in tasks:
    tasks[choice]()
else:
    print("Такой задачи нет")