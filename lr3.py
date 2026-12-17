# Задача 1
def power(a, n):
    if n == 0:
        return 1
    return a * power(a, n - 1)


print(power(2, 3))
print(power(5, 0))


# Задача 2
def sum_digits(number):
    if number == 0:
        return 0
    return number % 10 + sum_digits(number // 10)


print(sum_digits(12345))


# Задача 3
def binary_search(arr, target, left=0, right=None):
    if right is None:
        right = len(arr) - 1
    if left > right:
        return -1
    mid = (left + right) // 2
    if arr[mid] == target:
        return mid
    if target < arr[mid]:
        return binary_search(arr, target, left, mid - 1)
    return binary_search(arr, target, mid + 1, right)


my_list = [10, 20, 30, 40, 50, 60, 70]
print(binary_search(my_list, 40))
print(binary_search(my_list, 99))


# Задача 4
def find_max(arr):
    if len(arr) == 1:
        return arr[0]
    mid = len(arr) // 2
    left_max = find_max(arr[:mid])
    right_max = find_max(arr[mid:])
    return left_max if left_max > right_max else right_max


numbers = [3, 7, 1, 9, 4, 2]
print(find_max(numbers))


# Задача 5
import time


def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


def tail_fibonacci(n, accumulator=1, previous=0):
    if n == 0:
        return previous
    if n == 1:
        return accumulator
    return tail_fibonacci(n - 1, accumulator + previous, accumulator)


n = 35

start_time = time.time()
print(f"Fibonacci({n}) = {fibonacci(n)}")
print(f"Time taken (Naive): {time.time() - start_time:.6f} seconds")

start_time = time.time()
print(f"Tail Fibonacci({n}) = {tail_fibonacci(n)}")
print(f"Time taken (Tail): {time.time() - start_time:.6f} seconds")


# Задача 6*
def deep_flatten(lst):
    result = []
    for element in lst:
        if isinstance(element, list):
            result.extend(deep_flatten(element))
        else:
            result.append(element)
    return result


complex_lst = [1, [2, [3, 4], 5], 6, [[7], 8]]
print(deep_flatten(complex_lst))