# if statements is works like if this is true do this otherwise do nothing
a=89
if a>=90:
    print("A grade")

#else statement works like if statemnet is true then do the if statemnet code or run the else statement code 
b=34.9
if b>=35:
    print("pass")
else:
    print("fail")

#elif works like if the first if statement is false then check the elif statement and if it is true then run the code of elif statement otherwise run the else statement code

c=91
if c>=90:
    print("Grade A")
elif c>=80:
    print("Grade B")
elif c>=70:
    print("Grade C")
else:
    print("Grade D")

#nested if statement is used when we want to check multiple conditions and we can use if statement inside another if statement

d=73
project=False
if d>=90:
    if project==True:
        print("A+")
    else:
        print("A")
elif d>=80:
    if project==True:
        print("B+")
    else:
        print("B")
elif d>=70:
    if project==True:
        print("C+")
    else:
        print("C")
else:
    print("D")

#inline if statement is used when we want to write the if statement in a single line and their result can be stored in the variable and we can use the variable later in the code

# e=69
# result = "D" if e>=70 else "F"
# print(result)


# match case statement is used when we want to check multiple conditions and we can use match case statement instead of if elif else statement and it is more readable and easy to understand
# con="India"
# match con:
#     case "India":
#         print("IN")
#     case "Germany":
#         print("DE")
#     case "United States":
#         print("US")
#     case _:
#         print("Country not found")
