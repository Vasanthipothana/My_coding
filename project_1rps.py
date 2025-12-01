import random
rock='👊'
paper='✋'
scissors='✌️'
game_images=[rock,paper,scissors]
user_choice=int(input("Enter your Choice: Type 0 for rock,1 for paper,2 for sicissors:---"))
if user_choice>=3 or user_choice<0 :
    print("invalid choice, you lose")
else:
    print(game_images[user_choice])
    computer_choice=random.randint(0,2)
    print("computer choose:")
    print(game_images[computer_choice])
    if computer_choice==user_choice:
        print("it's a darw")
    elif computer_choice==0 and user_choice==2:
        print("you lose")
    elif user_choice==0 and computer_choice==2:
        print("you win")
    elif computer_choice>user_choice:
        print("you lose")
    elif user_choice>computer_choice:
        print("you win")
