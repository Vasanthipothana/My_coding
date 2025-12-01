exam=input("is student  attend the exam:--")
if exam=="Yes" :
    print("present")
    marks=int(input("enter your marks:--"))
    if marks>=90:
        print("conrats you got A+ grade")
    elif marks>=80:
        print("congrats you get A grade")
    elif marks>=70:
        print("congrats you got B Grade, you can do more")
    elif marks>=60:
        print("congrats you got c Grade improve more")
    elif marks>=50:
        print("congrats you got D Grade concentrate more")
    elif marks>=40:
        print("congrats you got E Grade better luck nxt time")
    else:
        print("fail in exam")
else:
    print("absent")