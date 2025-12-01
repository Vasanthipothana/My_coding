# height=int(input("enter your height:--"))
# if height>=3:
#     print("you are allowed for roller coaster")
#     age=int(input("enter your age:--"))
#     if age>18:
#         print("entry ticket cost is  500")
#     else:
#         print("entry ticket is 250")
# else:
#     print("your ate not allowed for roler coaster")



#elif:
height=int(input("enter your height:--"))
if height>=3:
    print("you are allowed for roller coaster")
    age=int(input("enter your age:--"))
    if age>18:
        print("entry ticket cost is  500")
    elif age<18:
        print("entry ticket is 250")
else:
    print("your ate not allowed for roler coaster")
