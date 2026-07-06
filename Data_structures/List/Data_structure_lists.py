# How to create an list:
# Method1:
lists=[1,2,3,4]
print(lists)
print(type(lists))
lists1=[1,'a',True,3+2j] # List can allows any datatypes inside the lists 
print(lists1)

#Method2:
letters='Python'
print(list(letters))


######### Nested List Like matrix ###################
matrix=[[1,2],['a','b']]
print(matrix)
print(type(matrix))

######## How to access and read: ######################
'''
Two important things
1.Slicing
2.Indexing
'''
############ Indexing ############
ls=[1,2,3,4]
print(ls[-1])

# How to use indexing in the matrix or nested lists
matrix=[[1,2,3,4],
        ['a','b','c','d']]
print(matrix[0][3])

################# Slicing ###############
# two access or retrive the one or more characters from the list
lst1=['a','b','c','d']
print(lst1[:2])
print(lst1[2:])
print(lst1[1:3])

# How to use the slicing in the nested loops:
matrix=[[1,2,3,4],
        ['a','b','c','d']]
print(matrix[0][:3])
