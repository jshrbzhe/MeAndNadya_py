from typing import Any, Dict, List


# задание 1
def sum_numbers(*args: float) -> float:
    """Возвращает сумму переданных числовых аргументов.

    Args:
        *args: Произвольное количество чисел.

    Returns:
        Сумма переданных чисел. Если аргументов нет — 0.
    """
    return sum(args)


print(sum_numbers(1, 2, 3, 4, 5))


# задание 2
def build_user_profile(user_id: int, **kwargs: Any) -> Dict[str, Any]:
    """Создаёт профиль пользователя.

    Args:
        user_id: Обязательный идентификатор пользователя.
        **kwargs: Дополнительная информация о пользователе.

    Returns:
        Словарь с user_id и дополнительными данными.
    """
    profile = {"user_id": user_id}
    profile.update(kwargs)
    return profile


profile = build_user_profile(
    101,
    name="Анна",
    status="online",
    email="anna@example.com"
)
print(profile)


# задание 3 (файл 3.py)
def calc_avg(numbers: List[float]) -> float:
    """Вычисляет среднее арифметическое списка чисел.

    Args:
        numbers: Список чисел.

    Returns:
        Среднее арифметическое. Если список пуст — 0.0.
    """
    if not numbers:
        return 0.0

    return sum(numbers) / len(numbers)


def fmt_fio(parts: List[str], capitalize: bool = True) -> str:
    """Форматирует ФИО из списка частей.

    Args:
        parts: Список частей ФИО.
        capitalize: Если True, приводит слова к виду с заглавной буквы.

    Returns:
        Строка с ФИО, разделённая пробелами.
    """
    fio = " ".join(parts)

    if capitalize:
        return fio.title()

    return fio


def filter_scores(data_dict: Dict[str, int], min_value: int) -> Dict[str, int]:
    """Фильтрует словарь оценок по минимальному значению.

    Args:
        data_dict: Словарь вида {предмет: оценка}.
        min_value: Минимальная допустимая оценка.

    Returns:
        Новый словарь только с оценками >= min_value.
    """
    result = {}

    for key, value in data_dict.items():
        if value >= min_value:
            result[key] = value

    return result


# Примеры выполнения для задания 3
print(calc_avg([10, 20, 30, 40]))
print(fmt_fio(["петров", "иван", "сергеевич"]))
print(fmt_fio(["сидорова", "анна", "валерьевна"], capitalize=False))

scores = {"math": 95, "history": 78, "english": 88, "art": 92}
print(filter_scores(scores, 90))


# задание 4
call_counter = 0


def increment_counter() -> None:
    """Увеличивает глобальный счётчик вызовов на 1."""
    global call_counter
    call_counter += 1


increment_counter()
increment_counter()
increment_counter()
print(call_counter)


# задание 5
def format_report(report_title: str, *data: str, **properties: Any) -> None:
    """Выводит отформатированный отчёт.

    Args:
        report_title: Название отчёта.
        *data: Пункты отчёта.
        **properties: Метаданные отчёта.
    """
    print(f"--- Отчет: {report_title} ---")
    print("Данные:")

    for item in data:
        print(f" - {item}")

    print()
    print("Свойства:")

    for key, value in properties.items():
        print(f" - {key}: {value}")

    print("-" * 30)


format_report(
    "Ежедневный отчет",
    "Продажи выросли на 10%",
    "Новых клиентов: 5",
    author="Сидоров А.В.",
    date="2025-11-04"
)


# задание 6*
def find_common_elements(list1: List[int], list2: List[int]) -> List[int]:
    """Возвращает общие элементы двух списков без дубликатов.

    Args:
        list1: Первый список чисел.
        list2: Второй список чисел.

    Returns:
        Список уникальных элементов, которые есть в обоих списках.
    """
    return list(set(list1) & set(list2))


list1 = [1, 2, 3, 4, 5, 5]
list2 = [4, 5, 6, 7, 8, 5]
common = find_common_elements(list1, list2)
print(common)