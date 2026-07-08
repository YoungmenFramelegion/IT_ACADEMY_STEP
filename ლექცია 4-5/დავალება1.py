def encode_utf8(text):
    return text.encode('utf-8')

string = "გამარჯობა, Python!"
encoded = encode_utf8(string)
print(encoded)