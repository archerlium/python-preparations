price = 70

def calculate():
    name = input("enter name: ")
    amount = int(input("how many items: "))
    total = amount * price
    '''This is a docstring to explain a function'''
    print(name," Your total amount: ",amount, " Items for price of: ", price, " each will cost: ",total,sep="")

#calculate()
#calculate()

#while(input("type 'y' to calculate sale details: ") == 'y'):
    #calculate()


def add_values():
    return 10 + 5

print(add_values())  # Kall funksjonen med parenteser for å få resultatet
