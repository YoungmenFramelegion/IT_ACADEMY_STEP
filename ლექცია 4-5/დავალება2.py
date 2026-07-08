def process_string(text):
    text = text.strip()
    text = text.lower()
    text = text.replace("python", "Python")
    text = text + "Python"
    return text

string = "  Python is funny     "
result = process_string(string)
print(result)