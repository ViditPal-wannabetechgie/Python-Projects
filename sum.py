N = int(input("What is your input? :"))

even_sum = 0
odd_sum = 0

for i in range(1,N+1):
    if i%2==0:
        even_sum = even_sum + i
        print("It is even")
    else:
        odd_sum = odd_sum + i
        print("It is odd")


print(f"The total of even sum is {even_sum}")
print(f"The total of odd sum is {odd_sum}")