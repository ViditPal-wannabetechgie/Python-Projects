prices = []

for i in range(5):
    price = int(input("What are the prices of each item? :"))
    prices.append(price)

total_bill = sum(prices)
print(f"The Total bill is {total_bill}")

if total_bill > 1000:
    discounted_bill = total_bill - total_bill*0.10
    print(f"The final discounted bill will be {discounted_bill}")
else:
    print(f"Here is your {total_bill}")