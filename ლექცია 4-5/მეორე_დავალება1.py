my_list = []

while True:
    command = input("შეიყვანეთ ბრძანება (a/r/e): ")
    
    if command == 'a':
        number = int(input("შეიყვანეთ რიცხვი: "))
        my_list.append(number)
        print(my_list)
    
    elif command == 'r':
        number = int(input("შეიყვანეთ წასაშლელი რიცხვი: "))
        
        # ვამოწმებთ, არის თუ არა შეყვანილი რიცხვი სიაში
        if number in my_list:
            my_list.remove(number)
            print(my_list)
        else:
            print("შეცდომა: ეს რიცხვი სიაში არ მოიძებნა!")
            
    elif command == 'e':
        print("საბოლოო სია:", my_list)
        break
    
    else:
        print("არასწორი ბრძანება, სცადეთ თავიდან.")