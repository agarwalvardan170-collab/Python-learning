# ############# Variable scope #################

###########################################  1 - local scope ###############################
# def display():
#   Lastname = "Agarwal"
#   print("inside display function")
#   print(Lastname)
#   print("Inside the function global name ",Firstname) 

  
# def show():
#   global Firstname
#   Firstname = Firstname+"Agarwal"
#   print("inside show()")
  

# Firstname = "vardan"
# show()
# display()
# a = 3
# def show():
#   a += 5
#   print(a)
# show()
# a =1
# def x():
#   print("Inside f()",a)
# def y():
#   a =2
#   print("inside g()",a)
# def z():
#   global a
#   a = 3
#   print("inside h()",a)
  
# print("global",a)
# x()
# print("global",a)
# y()
# print("global",a)
# z()
# print("global",a)



#################### enclosing scope ##############
def outer_func():
  print("Inside outer function")
  x = 100
  def inner_func():
    nonlocal x
    x+=1
    print("inside inner function")
    print(x)
  inner_func()
  print("outside the inner function", )
x = 700
outer_func()
print("global : ",x)