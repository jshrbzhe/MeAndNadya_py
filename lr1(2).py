# задание 1
def create_counter():
    count = 0

    def counter():
        nonlocal count
        count += 1
        return count

    return counter


counter = create_counter()
print(counter())
print(counter())
print(counter())


# задание 2
def make_bold(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        return f"<b>{func(*args, **kwargs)}</b>"

    return wrapper


@make_bold
def get_text():
    return "Hello, World!"


print(get_text())


# задание 3
def logger(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Вызов функции {func.__name__} с аргументами: {args} {kwargs}")
        result = func(*args, **kwargs)
        print(f"Результат: {result}")
        return result

    return wrapper


@logger
def add(a, b):
    return a + b


add(5, 10)


# задание 4
def timer(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        elapsed = time.time() - start
        print(f"Время выполнения функции {func.__name__}: {elapsed:.4f} сек")
        return result

    return wrapper


@timer
def slow_func():
    for _ in range(1000000):
        pass


slow_func()


# задание 5
def safe_exec(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ZeroDivisionError:
            print("Ошибка: Деление на ноль!")
            return 0

    return wrapper


@safe_exec
def divide(a, b):
    return a / b


print(f"Результат 1: {divide(10, 2)}")
print(f"Результат 2: {divide(5, 0)}")


# задание 6*
def repeat(n):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            result = None
            for _ in range(n):
                result = func(*args, **kwargs)
            return result

        return wrapper

    return decorator


@repeat(3)
def greet(name):
    print(f"Привет, {name}!")


greet("Вася")