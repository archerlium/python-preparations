import calculatepay

hours=calculatepay.hourly_pay(40,10)
monthly=calculatepay.monthly(10,50)

print("Hourly pay: ",hours)
print("Monthly pay: ",monthly)




#set alias
import calculatepay as pay

hours=pay.hourly_pay(40,10)
monthly=pay.monthly(10,50)

print("Hourly pay: ",hours)
print("Monthly pay: ",monthly)
