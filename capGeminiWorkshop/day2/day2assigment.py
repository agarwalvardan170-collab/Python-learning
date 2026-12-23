########################### Count and locate an element ####################
# values = (4,7,4,2,4,9)
# target = 4
# ans = -1
# cnt =0
# for i in range(0,len(values)):
#   cnt = values.count(target)
#   if values[i] == target:
#     ans = i
#     break
# print(cnt)
# print(ans)

#####################   Tuple inspection with any() and all() #####
# def inspect_scores(scores):
#   a = any(score>40 for score in scores)
#   b = all(0<=score <=40 for score in scores)
#   return a,b

# scores = (35,68,91,42,77)
# print(inspect_scores(scores))

####################  Enumerate and reverse a tuple ##############
# students = ('Arav','Diya','Kabir','Meera')
# c = reversed(students)
# for i in c:
#   print(i)

#################### Set operation on course registration ############
# python_students = {'Asha', 'Ravi', 'Neha', 'Ishan'}

# java_students = {'Ravi', 'Ishan', 'Karan', 'Maya'}
# print(python_students.intersection(java_students))
# print(python_students.difference(java_students))
# print(python_students.union(java_students) - python_students.intersection(java_students))
# """isdisjoint ka mtlb hota hai ki koi common to nhi h do sets me ye dekhta h if common present it returns true otherwise false"""
# print(python_students.isdisjoint(java_students))

############## Remove duplicates while preserving a set ##############
# data = [10,20,10,30,20,40]
# c = set(data)
# c.add(50)
# c.discard(100)
# print("Final Set:",c)
# print("Length",len(c))

######################### set relationship checker #################33
# required = {'loops', 'functions'}
# completed = {'variables', 'loops', 'functions', 'lists'}
# print(required.issubset(completed))
# print(completed.issuperset(required))
# print(required.isdisjoint(completed))


