import math

#1 задание

# com  = input ("введите команду: ").strip().lower()

# match com:
#     case "left":
#         print("Иду влево.")
#     case "right": 
#          print("Иду вправо.")
#     case "staight":
#         print("Иду прямо.")
#     case "back":
#         print("Иду назад.")
# if com not in ["left", "right", "straight", "back"]:
#     print("Неизвестная команда.")




#2 задание

# psw = "qwertyuiop123"
# password = input("Введите пароль: ")
# confirmation = input("Подтвердите пароль: ")
# if password != confirmation:
#     print("Пароли не совпадают.")   
# else:
#     ent_password = input("Введите пароль для авторизации: ")

#     match ent_password:
#         case value if value == password:
#             print("Access")
#         case _:
#             print("Denied")  



# 3 задание

# text = input("Введите текст: ")
# print(f"Вы ввели: {text}")

# word = input("Введите слово для поиска: ")
# if word in text:
#     print(f"Слово '{word}' найдено в тексте.")


#4 задание

# year = int(input("Введите год: "))
# is_leap = year % 400 == 0 or (year % 4 == 0 and year % 100 != 0)    
# match is_leap:
#     case True:
#         print("Год високосный")
#     case False:
#         print("Год не високосный")



#5 задание

# def calculator(first, operator, second):
#     match operator:
#         case "+":
#             return first + second
#         case "-":
#             return first - second 
#         case "*":
#             return first * second
#         case "/":
#             if second == 0:
#              return "Ошибка: деление на ноль"
#             return first / second
#         case _:
#             return " неизвесная опция"


# parts = input("Введите выражение через пробел: ").split()

# if len(parts) != 3:
#     print("Нужно ввести два числа и знак через пробел")
# else:
#     try:
#         first = float(parts[0])
#         operator = parts[1]
#         second = float(parts[2])
#         print(calculator(first, operator, second))
#     except ValueError:
#         print("Числа введены неверно")