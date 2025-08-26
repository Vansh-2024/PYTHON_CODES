A = int(input("Enter the first number (A): "))
B = int(input("Enter the second number (B): "))
C = int(input("Enter the third number (C): "))

if A <= B and A <= C:
    print("Minimum number is:", A)
elif B <= A and B <= C:
    print("Minimum number is:", B)
else:
    print("Minimum number is:", C)
