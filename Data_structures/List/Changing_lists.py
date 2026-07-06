 # There are some things that are used to change the lists:
'''
append
insert
clear
remove
pop
Update
'''

######### append #########
lst=['a','b','c','d']
lst.append('x') # append the value at the end of the list
print(lst)

# using the append in the 2d matrix or nested lists 
matrix=[[1,2,3,4],
        ['a','b','c','d']]
matrix.append(['ak','vj','sk','ka'])
print(matrix)

# using the append to add the elemnts into the nested lists
lst1=[[1,2,3,4],
        ['a','b','c','d']]
lst1[1].append('x')
print(lst1)


########## Inserting ##############
lst1=['a','b','c','d']
lst1.insert(1,'e') # inswerting the elements at the specfic place 
print(lst1)

# using the insert in the 2d matrix or nested lists 
matrix1=[[1,2,3,4],
        ['a','b','c','d']]
matrix1.insert(1,['ak','vj','sk','ka'])
print(matrix1)

# using the insert to insert the elemnts into the nested lists
lst2=[[1,2,3,4],
        ['a','b','c','d']]
lst2[1].insert(1,'x')
print(lst2)

################## Clear ################## 
e=[1,2,3,4]
e.clear() # It clears the all value in the list
print(e)

# If we want to remove the particular value from the list it has to methods to do it:
#  By value - remove
#  By position - Pop

############### remove ###############
e=[1,2,3,4,1]
e.remove(1) # Removing the particular chacter from the list by according to its value 
print(e)

# Remove the value in the nested list using the remove   
fin=[[1,2,3,4],
        ['a','b','c','d'],
        ['f','g','h','i']]
fin[-1].remove('i')
print(fin)
############## Pop ################
e=['b','d','e','f']
e.pop(0)
e.pop( )
print(e)

# Poping the value in the nested list using the pop

fina=[[1,2,3,4],
        ['a','b','c','d'],
        ['f','g','h','i']]
fin[-1].pop(1)
print(fin)

########### Update #############
z=['b','d','e','f']
z[0]=1 # Update the value in the list acordig to the index
print(z)

# update the value in the nested list using the Update 
final=[[1,2,3,4],
        ['a','b','c','d'],
        ['f','g','h','i']]
final[-1]=['x','y','z']
final[0][1]=10
print(final)

########### Sort #################
letters=['y','m','n','b']
letters.sort() #For using the acsending order
print(letters)

letters=['v','d','e','h','k','l','n']
letters.sort(reverse=True) #For using the descending order
print(letters)

#Sorting the value in the matrix or nested lists
matrix=[['*','()','&','#'],
        [3,6,2,1,7,10],
        ['t','g','f','n','b']] 
matrix[-1].sort()
print(matrix)

####### Sorted #########$##
# It is function where is creates the new list with the sorted elemnts whereas the sort method performs the sorting in the list itself without creating the new list
letters=['v','d','e','h','k','l','n']
newlists=sorted(letters) # Ascending order
print(newlists)

letters=['v','d','e','h','k','l','n']
newlists=sorted(letters,reverse=True) # desending order
print(newlists)

########### Reverse ############
letters=['v','d','e','h','k','l','n']
letters.reverse() # Reversing the lists by without creating the new list
print(letters)

letters=['v','d','e','h','k','l','n']
newlists=list(reversed(letters))# it is didnt give the actual list it gives the iterator object to over come change it into list
print(newlists) 


######## Copying the lists ##########
#assingment operator
#shallow copy
#deep copy


####### Assignment operator ##########
letters=['v','d','e','h','k','l','n']
newletters=letters # By uisng the assignment operator it chage the value in the both the list in the original and the new list
print(letters)
print(newletters)
newletters.append('w')
print(newletters)

######## Shallow Copy ###########
letters=['v','d','e','h','k','l','n']
letterscopy=letters.copy() # It doesnt change the old list beasce it create an new copy of the list
letterscopy.pop(0)
print(letters)
print(letterscopy)

# During the copying of the nested list the copy doenst work dso we use import fuction to call the copy in the import function there are two function 
# copy()
# deep copy()

import copy as co
list1=[['1','2'],['a','x']]
newlist1=co.deepcopy(list1)
newlist1[0].append('b')
print(list1)
print(newlist1)

############# Iterators ###########
# enumerate
# reversed
# zip

letter=['c','v','b','m']
print(list(enumerate(letter)))
print(list(enumerate(letter, start=1))) # We can also define the start index
for row_num,i in enumerate(letter,start=1):
    print(row_num,i)


