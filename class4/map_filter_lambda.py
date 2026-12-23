numbers = [1,2,3,45,5]

################################### map ####################################

# def multipl(p):
#   return p**2

# str = map(multipl,numbers)
# print(list(str))
# print(list(map(lambda p:p**2,numbers)))

list1 = list(map(int,input().split()))
print(list1)


###################################### filter ##############################
## even
def multipl(p):
  return p%2==0

str = filter(multipl,numbers)
print(list(str))

## odd
def multipl(p):
  return p%2!=0

str = filter(multipl,numbers)
print(list(str))
