# list of numbers
num_list = [44, 23, 11, 8, 20, 56, 33, 55]

# user enters a number
user_num = int(input("Enter a number: "))

# check if the number is in the list
if user_num in num_list:
    print(f"{user_num} is in the list.")
else:
    print(f"{user_num} is not in the list.")
    