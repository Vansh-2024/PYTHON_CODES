A = int(input("Enter an integer: "))

odd_sum = 0

for i in range(1, A + 1):
    if i % 2 != 0:
        odd_sum += i

print("Sum of odd numbers from 1 to", A, "is:", odd_sum)
