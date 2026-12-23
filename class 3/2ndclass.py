name = "vardan"
age = 19
# print(type(name))
# print(type(age))

# print(id(name))
# print(id(age))

###################################################### NUMBERS ##########################################################

#1- int  
print(type(5))

#2 - float 
print(type(0.456788))

# strings
print(type('name'))
print(type("name"))
print(type("""name"""))

# Complex
print(type(5+6j))

# boolean

print(type(True))
print(type(False))


###############################       Sequence  - means contiuniation   #################################################
# 1 - list
# 2 - tuple
# 3 - string



####### list creation

l = []
l2  = [2,3,"true",(2)]
print(type(l2))


# always indexing will start from the zero
print(l2[0])
print(l2[1])
print(l2[2])
print(l2[3])


#modified - add something

l2[2] = "vardan"
print(l2)


#comphrencen
list1 = [1,2,3,4,5]
new = [i*i for i in list1]
print(new)

# Methods

# append
print(l2.append(3))
# len
print(len(l2))
#extend
l3 = [3,4,5,6]
l2.extend(l3)
print(l2)
#insert
l2.insert(1,30)
print(l2)
# count
print(l2.count(1))

#pop
print(l2.pop())

#sort
l3.sort()
print(l3)


a = [1,2,3,4,5]

#remove
a.remove(2)
print(a)

#copy
b = a.copy()

# clear
l2.clear()
print(l2)

# index
a.index
print(a)

############################################### Method of String ###################################

s1 = "vardan"

#upper
print(s1.upper())
#lower
print(s1.lower())
# Title
print(s1.title())
# Capitalise
print(s1.capitalize())

# len
print(len(s1))

#strip
print(s1.strip())

#split
print(s1.split())

#startswith
print(s1.startswith("a"))

#endswith
print(s1.endswith("n"))

#find
print(s1.find("a"))

#count
print(s1.count("a"))

#index
print(s1.index("a"))

#isdigit
print(s1.isdigit())

#isalpha
print(s1.isalpha())

#isalnum
print(s1.isalnum())

