# """ Create a program that calculates the total sales 
# amount based on the quantity sold and unit price."""

def total_sales(quantity, unit_price):
    if quantity <= 0 or unit_price <= 0:
        print('Quantity and unit price must be positive')
        return None

    total = quantity*unit_price
    print(f'Quantity sold: {quantity}')
    print(f'Unit price: ${unit_price:.2f}')
    print(f'Total sales: ${total:.2f}')
    return total

quantity = int(input("Enter quantity: "))
unit_price = float(input("Enter unit price: "))

total_sales(quantity, unit_price)