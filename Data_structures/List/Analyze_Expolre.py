########## Fuctions in list #############
'''
max
min
sum
len
all
any
'''
############# methods in list ###########
'''
.count()
.index()
'''
############ Operators in list ###########
'''
in
is
'''


########### Analyze and explore the list using the fuctions ##################
lst=[23,4,66,77,34,5,12,90,67,96]
print(max(lst))
print(min(lst))
print(sum(lst))
print(len(lst))
print(all(lst)) # return true if the all values are true or not empty 0 is consider as the empty 
print(any(lst)) # return true any of the is true or not empty 

########## Analyze and explore the list using the Methods #############

print(lst.count(12))
print(lst.index(96)) # Returns the first occurence of the numbers

########### Using operators #############
lst=[23,4,66,77,34,5,12,90,67,96]
lst1=[23,4,66,77,34,5,12,90,67,96]
print(id(lst))
print(id(lst1))
print(23 in lst)
print(lst==lst1)
print(lst<lst1)
print(lst is lst1) # Checks the memory address of the variable 
