from functools import reduce

def multiply_elements(numbers):
    try:
        return reduce(lambda x, y: x * y, numbers)
    except TypeError as e:
        return f"TypeError: {e}"