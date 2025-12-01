import random
letters = [
'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j',
'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't',
'u', 'v', 'w', 'x', 'y', 'z',
'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J',
'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T',
'U', 'V', 'W', 'X', 'Y', 'Z'
]

numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']

symbols = ['!', '@', '#', '$', '%', '^', '&', '*', '(', ')',
           '-', '_', '+', '=', '{', '}', '[', ']', ':', ';',
           '"', "'", '<', '>', ',', '.', '?', '/', '\\', '|', '`', '~']
print("welcomeeee to password generator!!!!!!")
n_letters=int(input("How many letters you want in pswd?\n"))
n_numbers=int(input("How many numbers you want in pswd?\n"))
n_symbols=int(input("How many symbols you want in pswd?\n"))
password_list=[]
for i in range(1,n_letters+1):
    char=random.choice(letters)
    password_list+=char
for i in range(1,n_numbers+1):
    char=random.choice(numbers)
    password_list+=char
for i in range(1,n_symbols+1):
    char=random.choice(symbols)
    password_list+=char
# print(f"the password is {password_list}")  #----before shuffling[the password is ['l', 'f', 'g', 'l', '7', '7', '1', ')', '*']]
random.shuffle(password_list)
# print(f"the password is {password_list}")#---- after shuffling[the password is [')', 'l', '*', 'f', '7', '7', 'l', '1', 'g']]
password="" 

for char in password_list:
    password+=char
print(f"the password is:-- {password}") # the password is:-- )l*f77l1g







