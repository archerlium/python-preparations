value1 = 10
try:
    print (value2) #Will cause error, value 2 is not defined

except NameError as msg:
    print("An error has occured: ", msg)

