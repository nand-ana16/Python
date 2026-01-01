#3. Display future leap years from current year to a final year entered by user.

a=int(input("Enter the year upto you want to find the leap years from current year(2025):"))
if a <2025:
    print("The year is under the current year 2025")
else:
    for i in range(2025,a+1):
        if i%4==0 and i % 100 != 0 or i% 400==0:
            print(i)
