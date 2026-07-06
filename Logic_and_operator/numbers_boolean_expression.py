print(bool()) #printing the boolean value of an empty string
# There are two bulit in function like any(), and all() which are used to check the boolean value of the iterable objects like list, tuple, set, dictionary etc
#for ex
email=""
phone="i"
username=""
print(any([email,phone,username])) #any() function will return True if any of the iterable object is True and it will return False if all the iterable objects are False
print(all([email,phone,username])) #all() function will return True if all the iterable objects are True and it will return False if any of the iterable object is False