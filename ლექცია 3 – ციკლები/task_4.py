total_sum = 0

while True:
    user_input = input("Enter a number (or 'sum' to finish): ")
    if user_input == "sum":
        break

    number = int(user_input)

    if number > 0:
        total_sum += number

print("Total sum of positive numbers:", total_sum)