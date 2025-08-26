number = int(input("Enter a number: "))

last_digit = abs(number) % 10
if number % 7 == 0 or last_digit == 5:
    print(f"{number} is divisible by 7 or its last digit is 5.")
else:
    print(f"{number} is not divisible by 7 and its last digit is not 5.")
