for i in (1,2,3,4,5):
    print("Round:",i)

items=(1,2,3,4,5,6,7,8,9,10)
for item in items:
    print(f"Round:{item}")


# For loop in lists:

items=[1,2,3,4,5,6,7,8,9,10]
for item in items:
    print(f"Round:{item}")

# For loop in string:

values="Python"
for value in values:
    print(f"Character:{value}")

# Range is bulit in function in python
for i in range(5): # it will print the numbers from 0 to 4 
    print(i)

for j in range(1,5): # We can include the start value so that it start with the start value and end with the before the one value of the end 
    print(j)
    '''
    Output:
    1
    2
    3
    4
    '''
for x in range(1,11,2): # we can also include the step value so step values is used for the skipping of the value 
    print(x)
    '''
    Output:
    1
    3
    5
    9
    we can also find the odd number by using this method 
    '''

for x in range(0,11,2): # we can also include the step value so step values is used for the skipping of the value 
    print(x)
    '''
    Output
    0
    2
    4
    6
    8
    10
    We can also find the even number by using this method
    '''

###########Chanllenge########
for i in range(11):
    print(7*i)

