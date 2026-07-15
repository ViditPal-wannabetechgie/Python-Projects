num = int(input("Enter a number"))
temp = num
order = len(str(num))
sum_of_power = 0

while num > 0:
    digit = num % 10
    sum_of_power = sum_of_power + digit**order
    num  = num // 10


if temp == sum_of_power:
    print("ARMSTRONG NUMBER")
else:
    print("NOT AN ARMSTRONG NUMBER")