N = int(input("Enter a positive integer: "))
if N > 0:
    total = 0
    for i in range(1, N + 1):
        total += i
    print("Sum of natural numbers from 1 to", N, "is:", total)
else:
    print("Please enter a positive integer.")
