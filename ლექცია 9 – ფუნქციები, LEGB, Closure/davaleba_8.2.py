def is_anagram(str1, str2):
    return sorted(str1.lower()) == sorted(str2.lower())


print(is_anagram("race", "care"))
print(is_anagram("Heart", "Earth"))
print(is_anagram("hello", "world"))