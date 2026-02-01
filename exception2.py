list = [1,2,3,4]
try: 
    for i in range(0,5):
        print(list[1],end=",")
except IndexError as msg:
    print()
    print("An error has eccoured: ",msg)
    