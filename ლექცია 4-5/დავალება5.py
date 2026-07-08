def encode_decode(text):
    encoded = text.encode('utf-8')
    print(encoded)
    
    decoded = encoded.decode('utf-8')
    print(decoded)

string = "Python is funny"
encode_decode(string)