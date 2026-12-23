# ############## Even or odd ###############
user = int(input())
if user%2==0:
  print("Even Number")
else:
  print("Odd Number")

######################## largest in three numbers #########
number1 = int(input("enter the first number"))
number2 =  int(input("enter the second number"))
number3 = int(input("enter the third number"))
if number1>number2 and number1>number3:
  print("number1 is large Number")
elif number2>number3:
  print("number2 is large Number")
else:
  print("number3 is large number")
  
#####################  Sum of Even Numbers ################
n  = int(input())
sum1 =0
for i in range(1,n+1):
  if i%2==0:
    sum1 += i
print("sum of even numbers ",sum1 )

################ Count Positive , Negative and Zero Values
numbers = [10,-5,0,20,-8,15,0]
positive = 0
negative =0
zero = 0
for i in numbers:
  if i<0:
    negative +=1
  elif i>0:
    positive+=1
  else:
    zero+=1
print(f"positive = {positive}, negative = {negative} zeroes = {zero}")  

############################ list indexing and slicing ###############
numbers = [10,20,30,40,50]
print("first element",numbers[0])
print("last element",numbers[-1])
print("slicing ",numbers[1:3])
print("Every second element",numbers[::2])
print("d0 the 30 exist in list",30 in numbers)

####################### Number pattern #################
n = int(input("Enter the number"))
for i in range(1,n+1):
  for j in range(1,i+1):
    print(j,end="")
  print()

########## remove duplicates #############
numbers = [10,20,10,30,20,40,30]
output = []
for i in numbers:
  if i not in output:
    output.append(i)
print(output)
############# second largest element #############
numbers = [12,45,23,67,45,89,67]
numbers.sort()
first_max = numbers[-1]
for i in range(len(numbers)-1,0,-1):
  if first_max > numbers[i]:
    print(numbers[i])
    break
else:
  print(-1)
################# Seperate Even and Odd Numbers ############
numbers = [12,7,9,20,15,8,11]
even = []
odd = []
for i in numbers:
  if i%2==0:
    even.append(i)
  else:
    odd.append(i)
print("even",even)
print("odd",odd)

###################### Student Marks Managment #############
marks = [78,85,92,65,85,72]
marks.append(88)
marks.insert(95,2)
max_l = max(marks)
min_l = min(marks)
count1 = marks.count(85)
average_l = sum(marks)/len(marks)
marks.sort()
marks.pop()
print("max of list",max_l)
print("min of list",min_l)
print("average of list",average_l)
print("count of occurence 85",count1)