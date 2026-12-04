from collections import Counter
import re


# Задание 1. Учет оценок студентов
print("Задание 1. Учет оценок студентов")
grades = []
for grade in (5, 4, 3, 5, 2):
    grades.append(grade)

print(f"Текущие оценки: {grades}")
grades.pop(0)
grades.pop()
average_grade = sum(grades) / len(grades)
print(f"Средний балл: {average_grade:.1f}")
print(f"Итоговые оценки: {grades}")


# Задание 2. Фильтрация списка чисел
print("\nЗадание 2. Фильтрация списка чисел")
numbers = [12, 57, 34, 89, 6, 73, 42, 18, 95, 50]
even_numbers = [number for number in numbers if number % 2 == 0]
numbers_over_50 = [number for number in numbers if number > 50]
print(f"Исходный список: {numbers}")
print(f"Четные числа: {even_numbers}")
print(f"Числа больше 50: {numbers_over_50}")


# Задание 3. Список задач
print("\nЗадание 3. Список задач")
tasks = []
while True:
    print("\n1 - Показать все задачи")
    print("2 - Добавить задачу")
    print("3 - Отметить задачу как выполненную")
    print("4 - Выйти")
    choice = input("Выберите действие: ").strip()

    if choice == "1":
        if tasks:
            print("Ваши задачи:")
            for index, task in enumerate(tasks, start=1):
                print(f"{index}. {task}")
        else:
            print("Список задач пуст.")
    elif choice == "2":
        description = input("Введите описание задачи: ").strip()
        if description:
            tasks.append(description)
            print("Задача добавлена.")
        else:
            print("Описание задачи не может быть пустым.")
    elif choice == "3":
        if not tasks:
            print("Список задач пуст.")
            continue

        print("Ваши задачи:")
        for index, task in enumerate(tasks, start=1):
            print(f"{index}. {task}")
        try:
            task_number = int(input("Какую задачу выполнили? "))
        except ValueError:
            print("Введите номер задачи числом.")
            continue

        if 1 <= task_number <= len(tasks):
            completed_task = tasks.pop(task_number - 1)
            print(f'Задача "{completed_task}" удалена!')
        else:
            print("Задачи с таким номером нет.")
    elif choice == "4":
        break
    else:
        print("Неизвестная команда. Выберите число от 1 до 4.")


# Задание 4. Анализ температур
print("\nЗадание 4. Анализ температур")
temperatures = [15, 18, 12, 20, 16, 14, 19, 17, 13, 21, 15, 16, 18, 20]
average_temperature = sum(temperatures) / len(temperatures)
days_above_average = sum(
    temperature > average_temperature for temperature in temperatures
)
sorted_temperatures = sorted(temperatures)
fahrenheit_temperatures = [
    round(temperature * 9 / 5 + 32, 1) for temperature in temperatures
]

print(f"Температуры: {temperatures}")
print(f"Максимальная: {max(temperatures)}°C")
print(f"Минимальная: {min(temperatures)}°C")
print(f"Средняя: {average_temperature:.1f}°C")
print(f"Дней выше средней: {days_above_average}")
print(f"Температуры по возрастанию: {sorted_temperatures}")
print(f"Температуры в Фаренгейтах: {fahrenheit_temperatures}")


# Задание 5. Статистический анализ текста
print("\nЗадание 5. Статистический анализ текста")
print("Введите текст; завершите ввод пустой строкой:")
text_lines = []
while True:
    try:
        line = input()
    except EOFError:
        break
    if not line:
        break
    text_lines.append(line)

text_words = re.findall(r"[^\W\d_]+", "\n".join(text_lines).lower(), re.UNICODE)
if text_words:
    word_counts = Counter(text_words)
    longest_word = max(text_words, key=len)
    shortest_word = min(text_words, key=len)
    average_word_length = sum(map(len, text_words)) / len(text_words)
    print(f"Самое длинное слово: {longest_word}")
    print(f"Самое короткое слово: {shortest_word}")
    print(f"Средняя длина: {average_word_length:.1f}")
    print(f"Топ-5 слов: {word_counts.most_common(5)}")
else:
    print("Текст не содержит слов для анализа.")


# Задание 6. Игра «Крестики-нолики»
def display_field(field):
    print("   0  1  2")
    for row_index, row in enumerate(field):
        cells = ["_" if cell == " " else cell for cell in row]
        print(f"{row_index}  " + "  ".join(cells))


def has_winner(field):
    lines = field + [list(column) for column in zip(*field)]
    lines.extend(
        [
            [field[0][0], field[1][1], field[2][2]],
            [field[0][2], field[1][1], field[2][0]],
        ]
    )
    return any(line[0] != " " and line.count(line[0]) == 3 for line in lines)


print("\nЗадание 6. Игра «Крестики-нолики»")
field = [[" ", " ", " "] for _ in range(3)]
current_player = "X"
display_field(field)

for turn in range(9):
    while True:
        try:
            coordinates = input(
                f"Ход игрока {current_player} (строка, столбец от 0 до 2): "
            )
            row, column = map(int, re.split(r"[\s,]+", coordinates.strip()))
        except ValueError:
            print("Введите две координаты числами, например: 1,1.")
            continue

        if not (0 <= row <= 2 and 0 <= column <= 2):
            print("Координаты должны быть от 0 до 2.")
            continue
        if field[row][column] != " ":
            print("Эта клетка уже занята.")
            continue
        break

    field[row][column] = current_player
    display_field(field)

    if has_winner(field):
        print(f"Победил игрок {current_player}!")
        break
    if turn == 8:
        print("Ничья!")
        break
    current_player = "O" if current_player == "X" else "X"