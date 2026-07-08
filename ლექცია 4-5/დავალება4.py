import string

def is_valid(text):
    has_letter = any(c in string.ascii_letters for c in text)
    has_digit = any(c in string.digits for c in text)
    has_special = any(c in string.punctuation for c in text)
    
    return has_letter and has_digit and not has_special

string1 = "Python123"
string2 = "Python123!"

print(is_valid(string1))
print(is_valid(string2))