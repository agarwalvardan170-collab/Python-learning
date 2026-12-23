#######################  tuple ###################
tuple = (100,20.3,45,"abcd")
#print the data type
print(type(tuple))
# imutable  h ye - they dose not folow after changing asssignent items
#tuple[2] = 45
print(tuple)

# slice

print(tuple[0:3])

#comphrencen
tupple = (1,2,3,4,5,6)
tuple1 = (i*i for i in tuple)
print(tuple1)

#### Difference of the comphrense of list and tuple ######
list1 = [1,23,3,4,5,6]
list_comprehsen = [i*i for i in list1]
tupple = (1,23,45,6,3)
tupple_comphrence = tuple(i*i for i in tupple)
print(tupple_comphrence)
