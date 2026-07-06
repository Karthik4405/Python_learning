############## Unpacking the lists ################

person=['karthik',18,'Data Engineer','India']
name,age,role,country=person # Unpacking the all value to its respected headings 
print(name) 

########## Unpacking the lists using the Astricks * ############
person2=['krish',23,2026,'DE','Sri lanka']
name2,*details2,country2=person2 # by using the astricks we can combine the two are more attributes to once and only one astrick are allowed 
print(name2)
print(details2)

########### Unpacking the lists by using the Underscore_ ###############
person3=['krish',23,2026,'DE','Sri lanka']
name3,_,passoutyear,*details3,_=person3 # Underscore is used to skip or dlt the value of the res-ected headings or an attribute
print(name3)
print(passoutyear)
print(details3)
