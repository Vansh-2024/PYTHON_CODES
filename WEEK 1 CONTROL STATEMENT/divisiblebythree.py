number = int(input("Enter a number: "))

last_digit = abs(number) % 10
if number % 3 == 0 and last_digit == 4:
    print(f"{number} is divisible by 3 and its last digit is 4.")
else:
    print(f"{number} does not match both conditions.")
