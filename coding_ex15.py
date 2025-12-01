# program to find maximum numbber from a list of numbers

numbers=input("enter list of numbers:")
numbers_list=numbers.split()
count=0
for i in numbers_list:
    count+=1
print(f"the length of the list is :{count}")
for i in range(count):
    numbers_list[i]=int(numbers_list[i])


maximum_number=numbers_list[0] #[12,34,55] -- 12,
for numbers in numbers_list: #  12[12,34,55] yes 34 55
    if numbers>maximum_number: #false 34>12 True true
        maximum_number=numbers #--34 stored 55 stored 
print(f"maximum number is:{maximum_number}") #printed 55