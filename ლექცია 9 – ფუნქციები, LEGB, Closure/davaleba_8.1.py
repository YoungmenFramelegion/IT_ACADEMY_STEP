def print_fibonacci(n):
    a = 0
    b = 1
    
    for i in range(n):
        print(a, end=" ")
        a, b = b, a + b
    print() 


print("ფიბონაჩის 5 რიცხვი:")
print_fibonacci(5)

print("\nფიბონაჩის 10 რიცხვი:")
print_fibonacci(10)