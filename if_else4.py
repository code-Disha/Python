age=int(input("enter your age"))

if((age>=0)and(age<=10)):
    print("ticket price :free")
elif((age>=11) and (age<=40)):
    print("ticket price:1000")
elif(age>=41 and age<=65):
    print("ticket price:700")
else:
    print("ticket price:500")    



       