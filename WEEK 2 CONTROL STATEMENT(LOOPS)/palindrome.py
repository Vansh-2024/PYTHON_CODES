A = int(input("Enter an integer: "))
A_str = str(A)
if A_str == A_str[::-1]:
    print("Palindrome")
else:
    print("Not Palindrome")
