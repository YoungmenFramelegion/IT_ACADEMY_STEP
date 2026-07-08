# user enters a two-digit number
number = input("Enter a two-digit number: ")

# extract the digits
first_digit = int(number[0])
second_digit = int(number[1])

# calculate the sum of the digits
digit_sum = first_digit + second_digit

# display the result
print(f"The sum of the digits in {number} is: {digit_sum}")
