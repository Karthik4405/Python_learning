#######Control statements################
'''
break
Continue
Pass
'''
########Break statement######$####
names=['sridhar','gokul','','karthik']
print("----------------")
for name in names:
    if name=='':
        break # when the conditions statisfy they stops
    print(name)
    '''
    Output
    sridhar
    gokul
    '''
##############Continue statements##########
names=['sridhar','gokul','','karthik']
print("----------------")
for name in names:
    if name=='':
        continue # With the continue statement we can stop the current iteration of the loop, and continue with the next
    print(name)
    '''
    Output
    sridhar
    gokul
    karthik
    '''
########### PASS Statement #############
names=['sridhar','gokul','','karthik']
print("----------------")
for name in names:
    if name=='':
        pass 
    
    print(name)
