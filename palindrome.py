n = int(input("Enter a number: "))
s = str(n)
if s == s[::-1]:
    print("Palindrome")
else:
    print("Not Palindrome")
