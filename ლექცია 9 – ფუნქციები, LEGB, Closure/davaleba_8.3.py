def get_factorial(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result


print(get_factorial(5))
print(get_factorial(0))
print(get_factorial(4))