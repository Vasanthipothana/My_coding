# tuple1=(2,56,34,5,3,-1)
# for i in tuple1:
#     print(i)
# else:
#     print("loop successfully completed and we are in else block now")



# tuple1=(2,56,34,5,3,-1)
# for i in tuple1:
#     print(i)
#     if i==3:
#         break                      ;
# else:  #in the conditiionn else block wont execute
#     print("loop successfully completed and we are in else block now")



tuple1=(2,56,34,5,3,-1)
for i in tuple1:
    print(i)
    if i%6==0: # here the if is not hitted because there is no number divisible by 6 
        break
#     else:
#         print("there is no number divisible by 6 in these sequence")
else:
    print("there is no number divisible by 6 in these sequence")