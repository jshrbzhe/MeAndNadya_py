# задание 1
def squares_gen(n):
    for i in range(1, n + 1):
        yield i * i


gen = squares_gen(4)
for val in gen:
    print(val)


# задание 2
my_gen = (num for num in range(10, 21) if num % 2 == 0)

for num in my_gen:
    print(num)


# задание 3
def fibonacci(n):
    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a + b


for num in fibonacci(6):
    print(num)


# задание 4
def my_range(start, end, step):
    current = start
    while current < end:
        yield current
        current += step


for i in my_range(1, 3, 0.5):
    print(i)


# задание 5
def filter_logs(log_lst, keyword):
    for line in log_lst:
        if keyword in line:
            yield line


logs = [
    "INFO: Server started",
    "ERROR: Database connection failed",
    "INFO: User logged in",
    "ERROR: File not found"
]

for error in filter_logs(logs, "ERROR"):
    print(error)


# задание 6*
def flat_gen(nested_list):
    for sublist in nested_list:
        yield from sublist


matrix = [
    [1, 2, 3],
    [4, 5],
    [6, 7, 8, 9]
]

for num in flat_gen(matrix):
    print(num, end=" ")