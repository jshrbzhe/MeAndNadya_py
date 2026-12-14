# задание 1
def greet_user(name):
    print(f"Привет, {name}!")

greet_user("Алиса")


# задание 2
def simple_calculator(a, b, op):
    if op == '+':
        return a + b
    elif op == '-':
        return a - b
    elif op == '*':
        return a * b
    elif op == '/':
        if b == 0:
            return "Ошибка: деление на ноль"
        return a / b
    else:
        return "Неизвестный оператор"

result = simple_calculator(10, 5, '*')
print(result)


# задание 3
def power(num, exp=2):
    return num ** exp

print(power(3, 3))
print(power(5))


# задание 4
def find_max(a, b):
    return a if a > b else b

max_num = find_max(101, 25)
print(max_num)


# задание 5
def display_user_profile(name, age, city):
    print(f"Имя: {name}")
    print(f"Возраст: {age}")
    print(f"Город: {city}")

display_user_profile(age=28, name="Иван", city="Москва")


# задание 6*
def is_palindrome(s):
    s = s.lower().replace(" ", "")
    return s == s[::-1]

print(is_palindrome("топот"))
print(is_palindrome("python"))
print(is_palindrome("Топот"))