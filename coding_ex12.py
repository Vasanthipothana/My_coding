import random
l=input("enter everybodys name separated by comma:--")
l_list=l.split(",")
# length=len(l_list)
# random_choice=random.randint(0,length-1)
person=random.choice(l_list)
print(f"{person} will pay the bill for food")