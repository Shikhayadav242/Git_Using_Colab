n = int(input("Enter a number: "))
s = str(n)
power = len(s)

total = 0
temp = n
while temp > 0:
    digit = temp % 10
    total += digit ** power
    temp //= 10

if total == n:
    print("Armstrong number")
else:
    print("Not an Armstrong number")
