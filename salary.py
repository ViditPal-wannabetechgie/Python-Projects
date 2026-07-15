name = input("What is employee name? :")
basic_salary = int(input("What is your basic salary?"))

def calculate_salary(basic_salary):
    HRA = basic_salary*0.20
    DA = basic_salary*0.10
    Tax = basic_salary*0.05

    net_salary = HRA+DA+basic_salary-Tax

    return net_salary

final_net_salary = calculate_salary(basic_salary)
print("Employee:", name, "Net Salary:", final_net_salary)