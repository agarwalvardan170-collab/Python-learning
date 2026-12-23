# def add(a,b,*others):
#   sum =0 
#   for i in others:
#     sum+=int(i)
#   return a+b+sum
# print(add(2,3,3,4,5,6))
def add(b,a,x=10):
  print("This is my first function Add",a+b+x)

def sub():
  print("Subtract function is running....")

def multiply():
  print("Substract Function is running....")
########### this type positional argument
add(10,200,500)
  ########## this type is ketword argument
ab =add(a=200,b=400)
print(ab)
############## this type is default type def add(b,a,x=10):
