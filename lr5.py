from math import sqrt
import re


# Задание 1.
point_a = (3, 7)
point_b = (10, 2)
x1, y1 = point_a
x2, y2 = point_b
distance = sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)

print("Задание 1")
print(f"Точка A: {point_a}")
print(f"Точка B: {point_b}")
print(f"Расстояние между точками: {distance:.2f}")


# Задание 2. 
students = [
    ("Анна", 21, 4.5),
    ("Петр", 22, 4.2),
    ("Мария", 20, 4.8),
    ("Иван", 19, 3.9),
    ("Ольга", 23, 4.6),
]

print("\nЗадание 2")
print("Студенты старше 20 лет:")
for name, age, grade in students:
    if age > 20:
        print(f"- {name} ({age}), средний балл: {grade}")

best_student = max(students, key=lambda student: student[2])
print(
    f"\nЛучший студент: {best_student[0]}, "
    f"средний балл: {best_student[2]}"
)
print("\nСтуденты по имени:")
for name, age, grade in sorted(students, key=lambda student: student[0]):
    print(f"- {name} ({age}), средний балл: {grade}")


# Задание 3.
colors = {
    "красный": (255, 0, 0),
    "зеленый": (0, 255, 0),
    "синий": (0, 0, 255),
    "желтый": (255, 255, 0),
    "голубой": (0, 255, 255),
    "пурпурный": (255, 0, 255),
}

color_a = colors["красный"]
color_b = colors["синий"]
mixed_color = tuple((channel_a + channel_b) // 2 for channel_a, channel_b in zip(color_a, color_b))
color_to_invert = colors["желтый"]
inverted_color = tuple(255 - channel for channel in color_to_invert)

print("\nЗадание 3")
print(f"Смешение красного и синего: {mixed_color}")
print(f"Инверсия желтого: {inverted_color}")


# Задание 4.
print("\nЗадание 4")
text = input("Введите текст: ")
words = set(re.findall(r"\w+", text.lower(), flags=re.UNICODE))
long_words = {word for word in words if len(word) > 5}
has_keywords = bool(words & {"python", "programming"})

print(f"\nУникальные слова: {len(words)}")
print(f"Длинные слова: {long_words}")
print(f"Найдены ключевые слова: {has_keywords}")


# Задание 5. 
math_students = {"Alice", "Bob", "Charlie", "David"}
physics_students = {"Bob", "David", "Eve", "Frank"}
cs_students = {"Alice", "Charlie", "Eve", "Grace"}

all_three_courses = math_students & physics_students & cs_students
one_course = (
    (math_students - physics_students - cs_students)
    | (physics_students - math_students - cs_students)
    | (cs_students - math_students - physics_students)
)
math_not_physics = math_students - physics_students
all_students = math_students | physics_students | cs_students

print("\nЗадание 5")
print(f"Все три курса: {all_three_courses}")
print(f"Только один курс: {one_course}")
print(f"Математика но не физика: {math_not_physics}")
print(f"Всего студентов: {len(all_students)}")