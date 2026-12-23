# set
s1 = {1,2,3,4,5,6,7}

#frozenset
fs = frozenset([1,2,3,4,5,6,7])
print(fs)

#froznset Immutable

######################## set methoods ############################

# add
s1.add(11)

# remove
s1.remove(11)

# discard
s1.discard(11)

# pop
s1.pop()

#clear
s1.clear()
print(s1)

############################ Set Operations ##################################

s1 = {1,2,3,4}
s2 = {4,7,8,9}

# Union
print(s1|s2)
print("union method" , s1.union(s2))
#intersection
print(s1 &s2)
print("Intersection method",s1.intersection(s2))
# difference
print("Difference between s1",s1.difference(s2))
print(s1-s2)
print("Difference between s2",s2.difference(s1))
print(s2-s1)

print("Xor of sets",s2.__xor__(s1))
print(s1^s2)


