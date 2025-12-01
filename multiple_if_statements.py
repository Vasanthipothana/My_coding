height=int(input("enter your height:--"))
bill=0
if height>=3:
    print("hurray!!!!you can ride")
    age=int(input("please kindly enter your age:--"))
    if age<12:
        bill=150
        print("you have to pay 150rupees")
    elif age<=18:
        bill=250
        print("you have to pay 250rupees")  
    elif age>18:
        bill=500
        print("you have to pay 500rupees") 
    want_Photos=input("Do you you want to take   photo (y/n)")
    if want_Photos=="y":
        bill=bill+50
        print(f" your total bill is {bill}")
        print("Thank You For  Visiting........enjoy your ride")
    else:
        print(f" your total bill is {bill}")

else:
    print("sorry you cant ride")