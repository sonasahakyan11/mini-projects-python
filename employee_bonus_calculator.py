# """ Create a program that calculates an employee's bonus based on salary and bonus percentage."""

def employee_bonus_calculator(name, basic_salary, bonus_percentage):
    if basic_salary <= 0:
        print('Basic salary must be positive')
        return
    
    if bonus_percentage < 0:
        print('Bonus percentage must be positive')
        return 
    bonus_amount = basic_salary * bonus_percentage / 100
    total_salary = basic_salary + bonus_amount
    
    print('\nEmployee Bonus Summary.')
    print('-' * 23)
    print(f'Employee name: {name}')
    print(f"Basic salary is ${basic_salary:.2f}")
    print(f"Bonus percentage is {bonus_percentage:.2f}%")
    print(f"Bonus amount is ${bonus_amount:.2f}")
    print(f"Total salary is ${total_salary:.2f}")
    
    return bonus_amount, total_salary

name = input('Enter employee name: ')
basic_salary = float(input('Enter basic salary: '))
bonus_percentage = float(input('Enter bonus percentage: '))

employee_bonus_calculator(name, basic_salary, bonus_percentage)