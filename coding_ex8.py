year=int(input("enter the year:"))
if year % 4 ==0:
    if year % 100==0:
        if year % 400==0:
            print(f"{year} is Leap Year 3rd")
        else:
            print(f"{year} not Leap Year 4th")
    else:
        print(f"{year} Leap Year 2nd")
else:
    print(f"{year} not Leap Year 1st")
