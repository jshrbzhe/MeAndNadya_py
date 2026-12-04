
"""Практическая работа со строками."""


# Задание 1.
full_name = input("Введите фамилию, имя и отчество через пробел: ").split()
if len(full_name) != 3:
    raise ValueError("Нужно ввести фамилию, имя и отчество.")

formatted_name = " ".join(part[0].upper() + part[1:].lower() for part in full_name)
print(f"Добро пожаловать {formatted_name}")


# Задание 2.
text = input("\nВведите текст: ")
strings = input("Введите строку1 и строку2 через пробел: ").split()
if len(strings) != 2:
    raise ValueError("Нужно ввести ровно две строки через пробел.")

formatted_text = text.replace(strings[0], strings[1])
print(formatted_text)


# Задание 3.
text = input("\nВведите текст: ")
step = int(input("Введите шаг: "))
if step == 0:
    raise ValueError("Шаг не может быть равен нулю.")

print(text[::step])


# Задание 4.
text = input("\nВведите текст: ")
start, end = map(int, input("Введите начало и конец отрезка через пробел: ").split())
if not 1 <= start <= end <= len(text):
    raise ValueError(f"Границы должны быть в диапазоне от 1 до {len(text)}.")

print(text[start - 1:end])


# Задание 5.
text = input("\nВведите текст: ")
word = input("Введите слово для поиска: ")
if not word:
    raise ValueError("Слово для поиска не должно быть пустым.")

count = text.count(word)
first_index = text.find(word)
text_without_word = text.replace(word, "")
print(f"Количество вхождений: {count}")
print(f"Индекс первого вхождения: {first_index}")
print(text_without_word)
