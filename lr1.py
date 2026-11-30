# # 1 задача

# # number = int(input("Введите положительное целое число: "))
# # total = 0

# # while number > 0:
# #     digit = number % 10
# #     total += digit
# #     number //= 10

# # print(total)


# # 2 задача

# count = 0

# while True:
#     number = int(input("Введите число: "))

#     if number == 0:
#         break

#     count += 1

# print(count)



# #3 задача 

# text = input("Введите строку: ").lower().replace(" ", "")

# left = 0
# right = len(text) - 1
# is_palindrome = True

# while left < right:
#     if text[left] != text[right]:
#         is_palindrome = False
#         break

#     left += 1
#     right -= 1

# if is_palindrome:
#     print("Да, это палиндром")
# else:
#     print("Нет, это не палиндром")



# #4 задача

# from random import randint

# random_num = randint(1, 100)

# while True:
#     guess = int(input("Угадайте число: "))

#     if guess == random_num:
#         print("Угадал!")
#         break
#     elif guess < random_num:
#         print("Больше")
#     else:
#         print("Меньше")



# #5 задача 

# text = input("Введите строку: ")
# vowels = "аеёиоуыэюяaeiou"
# result = ""
# i = 0

# while i < len(text):
#     if text[i].lower() not in vowels:
#         result += text[i]

#     i += 1

# print(result)


# #6 задача

# symbol = input("Символ: ")
# height = int(input("Высота: "))
# width = int(input("Ширина: "))

# row = 0
# while row < height:
#     line = ""
#     column = 0

#     while column < width:
#         line += symbol
#         column += 1

#     print(line)
#     row += 1


# #7 задача

# symbol = input("Символ: ")
# height = int(input("Высота: "))
# width = int(input("Ширина: "))

# row = 0
# while row < height:
#     line = ""
#     column = 0

#     while column < width:
#         if row == 0 or row == height - 1 or column == 0 or column == width - 1:
#             line += symbol
#         else:
#             line += " "

#         column += 1

#     print(line)
#     row += 1


