year=int(input("Enter the 4 digits year:\n"))
if(year<1000 or year>9999):
    print("Error:the year should be 4 digits")
else:
    if((year%400==0) or (year%4==0 and year%100 !=0)):
        print(year,"is a leap year")
    else:
        print(year,"is not a leap year")
