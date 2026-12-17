# Задание 1
grades = []
grades.append(5)
grades.append(4)
grades.append(3)
grades.append(5)
grades.append(2)

print(f"Текущие оценки: {grades}")

grades.pop(0)
grades.pop()

average = sum(grades) / len(grades)
print(f"Средний балл: {average}")
print(f"Итоговые оценки: {grades}")


# Задача 2
numbers = [12, 45, 67, 23, 89, 34, 56, 78, 90, 15]

even_numbers = [n for n in numbers if n % 2 == 0]
greater_than_50 = [n for n in numbers if n > 50]

print(f"Исходный список: {numbers}")
print(f"Четные числа: {even_numbers}")
print(f"Числа больше 50: {greater_than_50}")


# Задача 3
tasks = []

while True:
    print("\nМеню:")
    print("1 - Показать все задачи")
    print("2 - Добавить задачу")
    print("3 - Отметить задачу как выполненную")
    print("4 - Выйти")

    choice = input("Выберите пункт: ")

    if choice == "1":
        if not tasks:
            print("Задач нет.")
        else:
            print("Ваши задачи:")
            for i, task in enumerate(tasks, 1):
                print(f"{i}. {task}")

    elif choice == "2":
        task = input("Введите описание задачи: ")
        tasks.append(task)
        print(f"Задача \"{task}\" добавлена!")

    elif choice == "3":
        if not tasks:
            print("Задач нет.")
        else:
            print("Ваши задачи:")
            for i, task in enumerate(tasks, 1):
                print(f"{i}. {task}")
            num = int(input("Какую задачу выполнили? "))
            if 1 <= num <= len(tasks):
                removed = tasks.pop(num - 1)
                print(f"Задача \"{removed}\" удалена!")
            else:
                print("Неверный номер.")

    elif choice == "4":
        print("Выход.")
        break

    else:
        print("Неверный выбор.")


# Задача 4
temperatures = [15, 18, 12, 20, 16, 14, 19, 17, 13, 21, 15, 16, 18, 20]

max_temp = max(temperatures)
min_temp = min(temperatures)
avg_temp = sum(temperatures) / len(temperatures)
days_above_avg = sum(1 for t in temperatures if t > avg_temp)
sorted_temps = sorted(temperatures)
fahrenheit = [t * 9 / 5 + 32 for t in temperatures]

print(f"Температуры: {temperatures}")
print(f"Максимальная: {max_temp}°C")
print(f"Минимальная: {min_temp}°C")
print(f"Средняя: {avg_temp:.1f}°C")
print(f"Дней выше средней: {days_above_avg}")
print(f"Отсортированные температуры: {sorted_temps}")
print(f"В Фаренгейтах: {fahrenheit}")


# Задача 5
import re
from collections import Counter

text = input("Введите текст: ")

words = re.findall(r"[а-яА-Яa-zA-Z]+", text.lower())

longest_word = max(words, key=len)
shortest_word = min(words, key=len)
avg_length = sum(len(w) for w in words) / len(words)
top_5 = Counter(words).most_common(5)

print(f"Самое длинное слово: {longest_word}")
print(f"Самое короткое слово: {shortest_word}")
print(f"Средняя длина: {avg_length:.1f}")
print(f"Топ-5 слов: {top_5}")


# Задача 6*
import random


def print_field(field):
    print("   0  1  2")
    for i, row in enumerate(field):
        print(f"{i}  " + "  ".join(cell if cell != " " else "_" for cell in row))


def check_win(field, player):
    lines = [
        field[0], field[1], field[2],
        [field[0][0], field[1][0], field[2][0]],
        [field[0][1], field[1][1], field[2][1]],
        [field[0][2], field[1][2], field[2][2]],
        [field[0][0], field[1][1], field[2][2]],
        [field[0][2], field[1][1], field[2][0]],
    ]
    return any(all(cell == player for cell in line) for line in lines)


def is_full(field):
    return all(cell != " " for row in field for cell in row)


field = [[" ", " ", " "], [" ", " ", " "], [" ", " ", " "]]
current = "X"

print_field(field)

while True:
    if current == "X":
        try:
            row, col = map(int, input("Ход игрока X: ").split(","))
        except ValueError:
            print("Введите координаты через запятую, например: 1,1")
            continue

        if not (0 <= row <= 2 and 0 <= col <= 2):
            print("Координаты вне поля.")
            continue
        if field[row][col] != " ":
            print("Клетка занята.")
            continue
        field[row][col] = "X"
    else:
        empty = [(r, c) for r in range(3) for c in range(3) if field[r][c] == " "]
        row, col = random.choice(empty)
        field[row][col] = "O"
        print(f"Компьютер O: {row},{col}")

    print_field(field)

    if check_win(field, current):
        print(f"Победил {current}!")
        break
    if is_full(field):
        print("Ничья!")
        break

    current = "O" if current == "X" else "X"