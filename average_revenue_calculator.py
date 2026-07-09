# """ Create a program that calculates the average revenue 
# over a given number of periods (days, weeks, or months). """

def average_revenue_calculator():
    periods = int(input("Enter number of periods: "))
    period_unit = input("Enter period unit of measurement: ")
    
    if periods <= 0:
        print('Number of periods must be positive')
        return 
    
    total_revenue = 0
    for i in range(periods):
        while True:
            revenue = float(input(f"Enter revenue for {i + 1} {period_unit}: "))
            if (revenue < 0):
                print('Revenue must be positive.')
            else:
                total_revenue += revenue
                break
        
    average_revenue = total_revenue / periods
    print(f'Total revenue is ${total_revenue:.2f}')
    print(f'Number of periods is {periods} {period_unit}')
    print(f'Average revenue is ${average_revenue:.2f} per {period_unit}')
    return average_revenue
    
average_revenue_calculator()