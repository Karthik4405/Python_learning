em="karthik@gmail.com"
no="L12345LiiIUYTHKNNGYOKLHG6789"
no=no.strip()
if no=="":
    print("Password must contains any values")
elif len(no)<=8:
    print("Password must contains 8 values")
elif no.isupper():
    print("password should contain one upper case")
elif no.islower():
    print("password should contain one lower case")
elif em==no:
    print("password should not same as the email")
elif no[0].isalpha() and no[0].isnumeric():
    print("password should start with leetr or alphbet") 
elif no[-1].isalpha() and no[-1].isnumeric():
    print("password should end with leetr or alphbet")

else:
    print("password is valid")