num_list = [44, 23, 11, 8, 20, 56, 33, 55]

# user enter number
user_num = int(input("Enter a number: "))

# check if entered number is greater than the third element of the list and less then last element of the list
if user_num > num_list[2] and user_num < num_list[-1]:
    print("The number is greater than the third element and less than the last element of the list.")
elif user_num == num_list[5]:
    print("equal")
else:
    print("None of the conditions were met.")