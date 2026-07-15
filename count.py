num = abs(int(input("Enter a number")))
count = 0

if num == 0:
    count = 1

while num>0:
    count = count + 1
    num = num // 10

print(f"Total digits count{count}")
