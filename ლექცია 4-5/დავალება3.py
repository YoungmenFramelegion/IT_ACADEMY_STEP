def first_half(text):
    half = len(text) // 2
    return text[:half]

string = "Python is funny"
result = first_half(string)
print(result)