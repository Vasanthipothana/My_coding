pizza_order=input("what size pizza you want s/m/l:---------")
bill=0
if pizza_order=="small":
    bill+=100
    print("you have to pay 100 Rupees")
elif pizza_order=="medium":
    bill+=200
    print("you have to pay 200 Rupees")
elif pizza_order=="large":
    bill+=300
    print("you have to pay 300 Rupees")
add_pepperoni=input("Do You want pepperoni y/n:----")   
if add_pepperoni=="y":
    if  pizza_order=="small":
        bill+=30
        print("you have to pay 130 Rupees")
    else:
        bill+=50  
extra_cheese=input("Do you want Extra Cheese y/n???")
if extra_cheese=="y":
    bill+=20
print(f"your total bill is {bill}")
print("Hurray!! Your order confirmed we will meet you soon with delicious pizza......!!!!!!")


    
