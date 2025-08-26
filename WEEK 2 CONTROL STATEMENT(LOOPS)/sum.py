N = int(input("Enter an integer: "))
N_abs = abs(N)
digit_sum = sum(int(digit) for digit in str(N_abs))
print("Sum of digits:", digit_sum)
