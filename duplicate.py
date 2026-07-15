user_input = input("Enter elements of the list")
my_list = user_input.split()

unique_list = []


for item in my_list:

    if item not in unique_list:
        unique_list.append(item)

    print("Unique list : ", unique_list)
    break