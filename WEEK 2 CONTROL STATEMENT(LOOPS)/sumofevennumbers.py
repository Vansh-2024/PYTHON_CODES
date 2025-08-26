A = int(input("Enter an integer: "))

even_sum = 0
for i in range(1, A + 1):
    if i % 2 == 0:
        even_sum += i
print("Sum of even numbers from 1 to", A, "is:", even_sum)
