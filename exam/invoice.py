def invoice():
    '''Function will print customer details such as name, address, invoice number, amount paid, item purchased, quantity of items, total cost of the order.'''
    name = "Jane Doe"
    address = "14 main road"
    invoice_nr = 12345
    amount = 4000
    item = "Jumping Castle"
    quantity = 2
    item_cost = 2000
    total = 4000


    '''Print details of invoice in formatted setting'''
    print("INVOICE".center(50))
    print()
    print(f"{name:<20} {'INVOICE NO:':<15} {invoice_nr}")
    print(f"{address:<20} {'AMOUNT DUE:':<15} {amount:.2f}")
    print()
    print(f"{'DESCRIPTION':<20} {'ITEMS':<5} {'COST':<10} {'TOTAL':<10}")
    print('-' * 50)
    print()
    print(f"{item:<20} {quantity:<5} {item_cost:.2f} {total:.2f}")
    print('-' * 50)
    print()
    print(f"{'Total':<30} {total:<10.2f}")
    print('-' * 50)
    print()


invoice()
#Print function
