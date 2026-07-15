marks = []

for i in range(5):
    mark = int(input("Enter your scores of 5 subject"))
    marks.append(mark)

total_sum = sum(marks)
print(total_sum)

avg = total_sum/len(marks)
print(avg)

Highest_score = max(marks)
print(Highest_score)

Lowest_score = min(marks)
print(Lowest_score)

if avg >= 40:
    print("You are passed")
else:
    print("You are failed but you will make it in life")