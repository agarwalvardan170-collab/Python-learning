arr = [1,2,3,4,5,67,8,9,10]
# def data(arr):
#   print("Sum of list",sum(arr))
#   print("Min of list",min(arr))
#   print("Avg of list",sum(arr)/len(arr))
# data(arr)
# def data(arr):
#   Sum = 0
#   Min = arr[0]
#   cnt =0
#   for i in arr:
#     Sum +=i
#     cnt+=1
#     if(Min<i):
#       Min = i
#   print("Sum of list",Sum)
#   print("Min of list",Min)
#   print("Avg of list",Sum/cnt)

# data(arr)


################## 2 - #################
# arr = [1,2,3,4,5,6]
# arr.append(1)
# arr.extend([1,2,3])
# arr.insert(1,2)
# arr.remove(4)
# arr.pop()
# arr.sort()
# print(arr)

#################### 3 - ################
# arr = [1,2,3,4,5,6]
# # arr.reverse()
# c =arr.remove
# print(c)
# print(arr)

############# 4 - ##########
# print([i**2 for i in range(1,21) if i%2 == 0 ])

########## 5- ##################
# arr = [1,2,3,4,5]
# k =2
# print(arr[k+1:]+arr[:k+1])

#################

# words = input().split()
# prefix = words[0]
# for i in words[1:]:
#     while not i.startswith(prefix):
#         prefix = prefix[:-1]
# print(prefix)

# words  = input().split()
# prefix = words[0]
# for  i in words[1:]:
#     while not i.startswith(prefix):
#         prefix = prefix[:-1]
# print(prefix)

# n = int(input())
# l1 = list(map(int,input().split()))
# l2 = []
# for i in range(0,len(l1)):
#     for j in range(i+1,len(l1)):
#         if l1[j]>l1[i]:
#             l2.append(j-i)
#             break
#     else:
#         l2.append(0)
# print(*l2)
# n = int(input())
# words = input().split()
# prefix = words[0]
# for i in words[1:]:
#     while not i.startswith(prefix):
#         prefix = prefix[:-1]
# print(prefix)


# Product_name , Price , Avability = list(map(str,input().split()))
# Price = float(Price)
# Avability = Avability.title()=='True' 
# print("Product Name",Product_name)
# print("Price", Price)
# # print("In Stock" ,Avability)

# Random_input = input()
# def is_float(s:str) -> bool:
#   try:
#       float1 = float(s)
#       if type(float1) == float:
#        return True
#   except ValueError:
#     return False
# if Random_input.isdigit():
#   print('int')
  
# elif Random_input.startswith("'") and Random_input.endswith("'") or Random_input.startswith('"') and Random_input.endswith('"'):
#   print("str")
# else:
#   float = is_float(Random_input)
#   if float == True:
#     print('float')
#   else:
#     print('This data type is different')

# caluculator = list(map(int,input().split()))
# operator = input()
# firstvalue = caluculator[0]
# secondvalue  = caluculator[1]
# match operator:
#   case '+' : print(caluculator[0] + caluculator[1])
#   case '-' : print(caluculator[0] - caluculator[1])
#   case '*' : print(caluculator[0] * caluculator[1])
#   case '/' : 
#     if secondvalue==0:
#       print('Error divisble by 0')
#     else:
#       print(caluculator[0] / caluculator[1])
#   case _:
#     print('Invalide Input')

# Number = int(input())
# for i in range(1,11):
#   print(Number, '*' , i  ,'=' ,Number*i)  

# Leap_Year = int(input())
# if (Leap_Year % 4==0 and Leap_Year % 100 != 0) or (Leap_Year % 400==0 ):
#   print('Leap Year')
# else:
#   print('Not Leap year')
  
# str1 = input()
# vowels = ["a","e","i","o","u"]
# Vowels = 0
# Consonants=0
# for i in str1:
#   if i.isdigit():
#     Digits+=1
#   elif i.isalpha():
#     if i in vowels:
#       Vowels+=1
#     else:
#       Consonants+=1
# print("Number of Vowels" , Vowels)
# print("Number of Constants", Consonants)
# print("Number of Digits" , Digits)

# firstvalue,secondvalue,operator = input().split()
# firstvalue=int(firstvalue)
# secondvalue = int(secondvalue)
# match operator:
#   case '+':print(firstvalue + secondvalue)
#   case '-':print(firstvalue + secondvalue)
#   case '*':print(firstvalue + secondvalue)
#   case '/':
#     if secondvalue==0:
#       print("Error divisble by zero")
#     else:
#      print(firstvalue + secondvalue)
#   case _: print("Invalide Inputs")
      
# Phone_Number = input()
# if len(Phone_Number)!=10:
#   print("you must give 10 numbers Only")
# else:
#   Phone_Number = int(Phone_Number)
#   digit = 0
#   sum =0
#   while Phone_Number >0:
#     digit = Phone_Number%10
#     sum += digit
#     Phone_Number = Phone_Number//10
#   print(sum)

# Natural_Number = int(input())
# for i in range(Natural_Number , 0 ,-1):
#   print(i , end =" ")

# Number = int(input())
# a = 0
# b = 1
# for i in range(Number):
#   print(a , end =" ")
#   c = a+b
#   a = b
#   b = c

# Number = int(input())
# for i in range(2,Number):
#   if Number%i==0:
#     print("False")
#     break
# else:
#   print('True')

# Number = int(input())
# if Number<0:
#   Number = -(Number)
# Check = Number
# rev = 0
# digit = 0
# while Number>0:
#   digit = Number%10
#   rev = rev*10 + digit
#   Number //=10
# if rev == Check:
#   print("Pailindrom")
# else:
#   print("Not a pailindrom")
  
# Firstside,SecondSide,ThirdSide =map(int,input().split()) 

# if Firstside+SecondSide > ThirdSide and ThirdSide+SecondSide > Firstside and Firstside+ThirdSide > SecondSide:  
#   if Firstside == SecondSide == ThirdSide:
#    print("Equilateral tringle")
#   elif Firstside == SecondSide or Firstside == ThirdSide or ThirdSide == SecondSide:
#    print("Isoscels tringle") 
#   elif Firstside != SecondSide or Firstside != ThirdSide or ThirdSide != SecondSide:
#    print("Scalene tringle")
# else:
#   print("It is Not Tringle")
  
# List1 = list(map(int,input().split()))
# for i in List1:
#   if i>=0 and i<=26:
#     print(chr(64 + i),end="")
#   elif i>=27 and i<=52:
#     print(chr(96 + (i - 26)))


########################################### STRING ##########################################
# str1 , check = input().split()
# cnt = 0
# c = len(check)
                     

# for i in range(len(str1) - c + 1): 
#     s = str1[i:i + c]               

#     if s == check:                 
#         cnt += 1              
        
# print(cnt)


# str1 , str2 = input().split()
# str1 = sorted(str1)
# str2 = sorted(str2)
# if str1==str2:
#   print(True)
# else:
#   print(False)

# str1  = input().replace(" ", "")
# alpha = ["a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z"]
# print(str1)
# for i in str1:
#   if i not in alpha:
#     print(False)
#     break
# else:
#   print(True)


###################### List   ################
# user = input().strip()
# list1 = list(map(int,user[1:-1].split(",")))
# list1 = sorted(list1)
# FirstInteger = list1[len(list1)-1]
# secondInteger = -5
# for i in range(len(list1)-1,0,-1):
#   if FirstInteger >list1[i]:
#     secondInteger = list1[i]
#     break
# if(secondInteger>-5):
#   print(secondInteger)
# else:
#   print("No second-highest score")


# user = input().strip()
# list1 = list(map(int,user[1:-1].split(",")))
# list1 = sorted(list1)
# lastitem = list1[len(list1)-1]
# firstitem = list1[0]
# ans = -1
# for i in range(firstitem,lastitem):
#   if i not in list1:
#     ans=i
#     break
# print(ans)
  
  
# user = input().strip()
# target = int(input())
# ans  = []
# nums = list(map(int,user[1:-1].sp lit(",")))

# for i in range(len(nums)):
#   for j in range(i+1,len(nums)):
#     if nums[i]+nums[j] == target:
#        ans.append(i)
#        ans.append(j)
#        break
#   if ans:
#     break
# print(ans)

# user = input().strip()
# pref = input().strip()

# temp = user[1:-1]
# list1 = temp.split(",")
# c = []
# cnt =0
# for i in list1:
#   cleaned = i.strip().replace('"', '').replace("'", "")
#   c.append(cleaned)

# for j in c:
#   if j.startswith(pref):
#     cnt+=1
# print(cnt)

########################### Tuple ###############################
# scores = tuple(map(int,input().split()))
# c = len(scores)
# sum = 0
# for i in scores:
#   sum+=i
# print(sum/c)

# fruitsname =input().strip()
# s = fruitsname[1:-1]
# parts = s.split(",")
# unique = []
# for i in parts:
#   cleaned = i.strip().replace('"','').replace('"',"")
#   unique.append(cleaned)
# seen = set(unique)
# print(tuple(seen))


# tuple1 = tuple(map(str,input().split()))
# print("Index of",tuple1[0] , 0)
# user = input().strip()

# temp = user[1:-1]
# parts = temp.split(",")
# unique = []
# for i in parts:
#   clened = i.strip().replace('"','').replace("'","")
#   unique.append(clened)
  
# print("Index of",unique[0],0)

# tuple1 = input().strip()
# temp = tuple1[1:-1]
# parts = temp.split(",")
# unique = []
# for i in parts:
#   cleaned = i.strip().replace('"','').replace("'","")
#   unique.append(int(cleaned))
# print(unique)
# print(list(tuple(map(int,input().split()))))

# dublicate_1 = input().strip()
# temp = dublicate_1[1:-1]
# parts = temp.split(",")
# dublicat = []
# for i in parts:
#   cleaned = i.strip().replace('"','').replace("'","")
#   dublicat.append(cleaned)

# dublicate_2 = input().strip()
# temp1 = dublicate_2[1:-1]
# parts1 = temp1.split(",")
# dublicat1 = []
# for i in parts1:
#   cleaned1 = i.strip().replace('"','').replace("'","")
#   dublicat1.append(cleaned1)
  
# common = []
# for i in dublicat:
#   common.append(int(i))
# for j in dublicat1:
#   common.append(int(j))
# a = set(common)
# b = list(a)
# c = sorted(b)
# print(tuple(c))

# dublicate_1 = input().strip()
# temp = dublicate_1[1:-1]
# parts = temp.split(",")
# dublicat = []
# for i in parts:
#   cleaned = i.strip().replace('"','').replace("'","")
#   dublicat.append(cleaned)

# dublicate_2 = input().strip()
# temp1 = dublicate_2[1:-1]
# parts1 = temp1.split(",")
# dublicat1 = []
# for i in parts1:
#   cleaned1 = i.strip().replace('"','').replace("'","")
#   dublicat1.append(cleaned1)
  
# s1 = set(dublicat)
# s2 = set(dublicat1)
# c = s1.intersection(s2)
# print(tuple(c))


# list1 = eval(input().strip())
# k  = int(input().strip())
# c =len(list1)
# k = k%c
# print(list1[-k:]+list1[:-k])


# s = input().strip()
# k = int(input().strip())
# left = 0
# for i in range(len(s)):
  
# arr=eval(input())
# ans=[]
# r=len(arr)
# c=len(arr[0])
# for i in range(r):
#   s=0
#   for j in range(c):
#     s+=arr[i][j]
#   ans.append(s)
# for j in range(c):
#   s=0
#   for i in range(r):
#     s+=arr[i][j]
#   ans.append(s)
# print(ans)    
    
    
    
    
# c  = int(input())
# def prime(c):
#   if c<2:
#     return False
#   for i in range(2,c):
#     if c%i==0:
#       return False
#   else:
#     return True
# def reversedigit(c):
#   digit = 0
#   reverse_number = 0
#   rev = 0
#   while c!=0:
#     digit = c%10
#     reverse_number = reverse_number*10 + digit
#     c = c//10
#   return reverse_number

# flag = prime(c)
# if flag==True:
#   k =  reversedigit(c)
#   print("reversed number",k)
#   flag = prime(k)
#   if flag==True:
#     print("prime")
#   else:
#     print("not prime")
# else:
#   print("not prime")

################################# MISSING NUMBER ##########################
# c = list(map(int ,input().split()))
# number = 0
# for i in range(1,len(c)+2):
#   number += i

# print("Missing number", number-sum(c))
  
########################## Animals and pens fit check ##############
######################### Second larger element ################
# list1 = list(map(int,input().split()))
# remove_duplicate = set(list1)
# list2 = list(remove_duplicate)
# list2.sort()
# if len(list2) == 0:
#   print("Remove",-1)
# else:
#   print("list2",list2)
#   print("Second largest element",list2[-2])

######################### Code Name ##########################
# first,last = input().title().split()
# print(first[:1]+"."+last[:])
######################## Cyclic Rotation Check #################
# s1 = input()
# s2 = input()
# if len(s1)!= len(s2):
#   print(False)
# else:
#   for i in s1:
#     if i not in s2:
#       print(False)
#       break
#   else:
#     print(True)
########################### Climbing Stairs ########################













######################### Ugly Number ##################
# n = int(input())
# def checkugly(n):
#   if n<=0:
#     return False
#   for i in [2,3,5]:
#     while n%i==0:
#       n=n//i
#   return n==1

# print(checkugly(n))

####################################### Reverse Vowels of a string #####################
# k = input()
# s = list(k)
# i = 0
# j = len(s) - 1
# c = "aeiou"
# while i<j:
#   if s[i].lower() in c and s[j].lower() in c:
#     s[i],s[j] = s[j] , s[i]
#     i+=1
#     j-=1
#   elif s[i].lower() not in c:
#     i+=1
#   elif s[j].lower() not in c:
#     j-=1
# print("".join(s))

########################### 1 - Student marker anaylzer ####################################
# size = int(input())
# l1 = list(map(int,input().split()))
# l1.sort()
# high = l1[-1]
# low = l1[0]
# len1 = len(l1)
# cnt = 0
# sum =0
# for i in l1:
#   sum+=int(i)
# Average = sum/len1
# for i in l1:
#   if int(i)>Average:
#     cnt+=1
# print(high,low,f"{Average:.2f}",cnt)
    

############################ 2 - Vowel Frequency tracker #####################3
# str = input().strip().lower()
# A = 0
# E = 0
# I = 0
# O = 0
# U = 0
# for i in str:
#   if i == "a":
#     A+=1
#   elif i=="e":
#     E+=1
#   elif i=="i":
#     I+=1
#   elif i=="o":
#     O+=1 
#   elif i=="u":
#     U+=1 
# print(f"a={A} e={E} i={I} o={O} u={U}")


##################################### 3 - Unique  Attendence Counter ####################
# size = int(input())
# l1 = set(list(map(int,input().strip().split())))
# l2 = list(l1)
# l2.sort()
# for i in l2:
#   print(i,end=" ")

############################################### 4- Tempreture ############################333
# s,t = input().strip().split(" ")
# l1 = list(map(int,input().strip().split()))
# position = -1
# cnt = 0
# for i in range(0,len(l1)):
#   if l1[i] >int(t):
#     position = i+1
#     break

# for i in l1:
#   if int(i)>int(t):
#     cnt+=1
# l1.sort()
# high = l1[-1]
# print(f"{cnt} {position} {high}")

################################ 5 -Lucky Digit #########################################

# s = int(input())
# digit =0
# sum = 0
# while s>0:
#   digit = s%10
#   sum +=digit
#   s=s//10
# s1 = str(sum)
# s3 =0
# for i in s1:
#   s3 += int(i)
# print(s3)
  
####################### 7 - Word Reverser #################
# s = list(map(str,input().strip().split()))
# s.reverse()
# for i in s:
#   print(i,end=" ")


################### 8 - Leap Year Counter ##############
# s,t = map(int,input().strip().split())
# cnt=0
# for i in range(s,t+1):
#   if (i%4==0 and i%100!=0) or (i%400==0):
#     cnt+=1
# print(cnt)

################# 9 - Transaction Balance Manager ################
# balance = int(input())
# times = int(input())
# i=1
# cnt =0
# while(i<=times):
#   Do,pay= map(str,input().strip().split())
#   if Do=="D":
#     balance+=int(pay)
#   elif Do=="W":
#     if int(pay)<= balance:
#       balance-=int(pay)
#     else:
#       cnt+=1
#   i+=1
# print(f"{balance} {cnt}")

#################################  10 - Sensor Reading  Validator #####################
# size = int(input())
# l_w , h_w = map(int,input().split())
# li = list(map(int,input().strip().split()))
# c = 0
# ans = 0
# valid =0
# unvalid=0
# for i in li:
#   if l_w <= i <= h_w:
#     valid+=1
#     c=0
#   else:
#     c+=1
#     ans=max(ans,c)
#     unvalid+=1

# print(valid,unvalid,ans)
  
########################### Library Boook Frequency Anaylze #################
# size = int(input())
# l1 = list(map(int,input().split()))
# l1.sort()
# ans =0
# h_g = 0
# c_t =0
# for i in l1:
#   c = l1.count(i)
#   if c>ans:
#     h_g = i
#     ans= c
#   if c==1:
#     c_t+=1
# print(f"{h_g} {ans}")
# print(f"{c_t}")

################################# Network Packet Orgnizer ################

# size = int(input())
# i=0
# d =dict()
# while i<size:
#   a,b = map(str,input().split())
#   if a not in d:
#    d[a] = b
#   i+=1
# c = sorted(d,key=int)
# if not c:
#     print(1)
# for i in c:
#   print(d[i],end=" ")
# print()
# ans =True
# for i in range(1,int(c[-1])+1):
#   if str(i) not in c:
#     print(i,end=" ")
#     ans = False
# if ans:
#   print("None")
################################################# Trending Words ##################################

# str = list(map(str,input().split()))
# target = int(input())
# d = {}
# for i in str:
#   value = str.count(i)
#   d[i] = value
# sorted_list = dict(sorted(d.items(), key=lambda x: (-x[1], x[0])))
# alphabetic_d = {}
# for key,values in sorted_list.items():
#   if target ==0:
#     break
#   print(key,values)
#   target -=1
  
#################################### 14 - Bracket Inspector ###############

# str = input().strip()
# stack = []
# pairs = {")":"(","]":"[","}":"{"}

# for i in str:
#   if i in "[({":
#     stack.append(i)
#   elif i in "])}":
#     if len(stack)==0:
#       print("No")
#       break
#     if stack[-1] == pairs[i]:
#       stack.pop()
#     else:
#       print("No")
#       break
# else:
#   if len(stack) ==0:
#     print("YES")
#   else:
#     print("NO")

######################## 15 Pair Sum Counter ###################
# size = int(input())
# l1 = list(map(int,input().split()))
# target = int(input())
# cnt =0
# for i in range(0,len(l1)):
#   for j in range(i+1,len(l1)):
#     if l1[i]+l1[j] == target:
#       cnt+=1
# print(cnt)
    
################################# 16 - Unique Streak #####################
# str = input().strip()
# l = []
# for i in str:
#   l.append(i)
# c = set(l)
# cnt = 0
# for i in c:
#   cnt+=1
# print(cnt)
  
################################# 17 - Longest Repeated Free Device Code #######################
# str = input().strip()
# k = int(input())
# left =0
# count = {}
# ans =0
# for i in range(0,len(str)):
#   ch = str[i]
#   count[ch] = count.get(ch,0)+1
#   while count[ch] >k:
#     count[str[left]] -=1
#     left+=1
#   ans = max(ans,i-left+1)
# print(ans)
################################## 18 - Minimum Resourse Allocation ######################















# ############################### 33 - Sequence Trend Analyzer ###############
# size = int(input())
# l1 = list(map(int, input().strip().split()))
# for i in range(1,len(l1)):
#   if l1[i-1]>l1[i]:
#     print(f"Trend: Decreasing")
#     break
#   elif l1[i-1]==l1[i]:
#     print(f"Trend: Mixed")
#     break
# else:
#   print(f"Trend: Increasing")
  
# ################ 24 - Prime Position Analyze ###############
# size = int(input())
# l1 = list(map(int,input().split()))
# cnt =0
# total =0
# for  i in range(len(l1)):
#   ### firstly we check the prime position
#   position = i+1
#   if position>=2:
#     for j in range(2,position):
#       if position%j==0:
#         break
#     else:
#       total += l1[i]
        
#         ####### ab jo prime position li h us position par value  prime h ya nhi
#       value = l1[i]
    
#       if value>=2:
#         for j in range(2,value):
#           if value%j==0:
#            break
#         else:
#           cnt+=1
# print(f"Prime Position Sum{total}")
# print(f"Prime Values: {cnt}")
# n = list(input())
# for i in n:
#   if i=="0":
#     print("Is duck")
#     break
# else:
#   print("not duck")
  
########### 1 - Prime no. #####################
# number = int(input("enter the number"))

# if number <= 1:
#     print("Number is not prime")
# else:
#     for i in range(2, number):
#         if number % i == 0:
#             print("Number is not prime")
#             break
#     else:
#         print("Number is prime")
  
########### 2 - Factorial ################
# number = int(input("enter the Number"))
# Fact = 1
# for i in range(number,0,-1):
#   Fact = Fact*i
# print(Fact)

######### 3 - Sum of digits  ################
# Number = int(input("Enter the Number"))
# digit = 0
# Sum = 0
# while(Number!=0):
#   digit = Number%10
#   Sum += digit
#   Number = Number//10
# print(Sum)

########## 4 - Even And Odd #################
# Number = int(input("Enter the Number"))
# if Number%2==0:
#   print("Even Number")
# else:
#   print("Odd Number")

######### 5 - Fibanocci  ##################
# Number = int(input("Enter the Number"))
# FirstNumber = 0
# SecondNumber = 1
# for i in range(1,Number+1):
#   print(FirstNumber)
#   Next = FirstNumber+SecondNumber
#   FirstNumber = SecondNumber
#   SecondNumber = Next

############# 6 -Palindrom error ################
# Name = input("Enter the Name")
# RName =Name[::-1]
# if Name!=RName:
#   print("It's Not Pailindrom")
# else:
#   print("It's  pailindrom")


############## 7 - Armstrong ##################
# Number = input("Enter the Armstrong Number")
# c = len(Number)
# digit = 0
# rev = 0
# d = int(Number)
# if d==0:
#   rev =0
# else:
#   while(d != 0):
#      digit = d % 10
#      rev += digit**c
#      d = d//10

# if(rev == int(Number)):
#     print("Number is Armstrong")
# else:
#     print("Number is not Armstrong")

######################### 8 - reverse the string ###########################
# String = input("Enter the string")
# Reverse_string  = String[::-1]
# print(Reverse_string) 
  
################## 9-  Sepsarate Digits and alpha ###########################
# string  = input("Enter the name")
# Digit = ""
# Isalpha = ""
# for i in string:
#   if(i.isdigit()):
#     Digit+=i
#   elif i.isalpha():
#     Isalpha+=i
# print("Digit",Digit)
# print("Isalpha",Isalpha)
    
    

###################### 10 - Leap Year ###################
# Year = int(input("Enter the year"))
# if(Year%400 ==0) or (Year%4==0) and (Year%100 !=0) :
#   print("It is leap year")
# else:
#   print("it is not leap year")

####################### 11 -Anagram String ################
# String1 = input("Enter the first String")
# String2 = input("Enter the second String")

# if len(String1) != len(String2):
#     print("String is not Anagram")
# else:
#     if sorted(String1) == sorted(String2):
#         print("String is Anagram")
#     else:
#         print("String is not Anagram")
  
##########################  12 -Separate vowels ,constants , white space from string
# String = input("Enter the string")
# Vowels = ['a','e','i','o','u']
# Svowels = ''
# Sconstants= ''
# Spaces = ''
# for i in String:
#   if( i.lower() in Vowels):
#     Svowels +=i
#   elif(i.isalpha()):
#     Sconstants +=i
#   elif(i.isspace()):
#     Spaces+=i
  
# print("Vowels:", Svowels)
# print("Consonants:", Sconstants)
# print("Spaces:", Spaces)

###################### Reel Views Runner-up ##############
# target = int(input())
# s1 = list(set(list(map(int,input().split()))))
# s1.sort()
# if len(s1)==0 or len(s1) == 1:
#   print(-1)
# else:
#   print(s1[-2])


################## Playlist Move to Back  Button #######################
# l = int(input())
# l1 = list(map(int,input().split()))
# k = int(input())
# k1 = k%l
# l1 = l1[k1:] + l1[:k1]
# print(l1)

################## story viewers who watched only once ###############
# target = int(input())
# l1 = list(map(int,input().split()))
# ans = 0
# l2 =[]
# for i in l1:
#   ans  = l1.count(i)
#   if ans==1:
#     l2.append(i)
# if len(l2)==0:
#   print(-1)
# else:
#   print(l2)

########### Two Kitchens One Delivery Queue ###################
# l1 = int(input())
# list1 = list(map(int,input().split()))
# l2 = int(input())
# list2 =  list(map(int,input().split()))
# queu = []
# queu.extend(list1)
# queu.extend(list2)
# queu.sort()
# print(queu)

#*************** Language app streak ************************##
# l1 = int(input())
# list1 = list(map(int,input().split()))
# max_length = 0
# start =0
# best_start = -1
# ans =0
# for i in range(0,len(list1)):
#     if list1[i] == 1:
#         if max_length==0:
#               start = i
#         max_length+=1
#         if max_length>ans:
#             ans =max(max_length,ans)
#             best_start = start
#     else:
#         max_length = 0
# if ans == 0:
#     print(-1)
# else:
#     print(ans, best_start + 1)   # 1-based position

  
    
#****************************first missing order id************************************##
# l1 = int(input())
# list1 = list(map(int,input().split()))
# list1.sort()
# sum1 = 0
# for i in range(list1[0],list1[-1]):
#   sum1+=i
# listsum = sum(list1)
# print(sum1-listsum)
  
#######################  7 #####################
# n = int(input())
# l1 = list(map(int,input().split()))
# target = int(input())
# cnt = 0
# for i in range(0,len(l1)):
#     for j in range(i+1,len(j)):
#         if l1[i]+l1[j]==target:
#             cnt+=1
#     break
# print(cnt)
            
################# 8 #########################
# n = int(input())
# l1 = list(map(int,input().split()))

# ans=float('-inf')
# for i in range(0,len(l1)):
#     max_sub =l1[i]
#     ans = max(ans,max_sub)
#     for j in range(i+1,len(l1)):
#         max_sub+=l1[j]
#         ans = max(ans,max_sub)
#     max_sub=0
# print(ans)
        
################### 9 #############
# n = int(input())
# l1= list(map(int,input().split()))
# l1.reverse()
# ans = 0
# ans1=[]
# for i in l1:
#     if i>ans:
#         ans = i
#         ans1.append(i)
# ans1.reverse()
# print(*ans1)
        
###################### 11 #############
# s1 = input().lower().split()
# s2 = "".join(s1)
# s3 =""
 
# for i in s2:
#     if (i!="") and (i not in  ",@#$%^&*?:;_-'"):
#             s3 +=i
# c = s3[::-1]
# print("YES" if c==s3  else "NO") 

#####################  12 #################
# l1 = input().lower()
# v_l = 0
# c_l=0
# for i in l1:
#     if i in "aeiou":
#         v_l+=1
#     elif i.isalpha():
#         c_l+=1
# print(v_l , c_l)
    
######################## 13 ################
# l1 = input()
# cnt =1
# char =""
# for i in range(1,len(l1)):
#     if l1[i]==l1[i-1]:
#         cnt+=1
#     else:
#         char+=l1[i-1]
#         char+=str(cnt)
#         cnt=1
# else:
#     char+=l1[-1]
#     char+=str(cnt)
#     cnt=1
    
# print(char)

################################# 14 #############
# l1 = input().lower().replace(" ", "")
# l2 = input().lower().replace(" ","")
# if len(l1) != len(l2):
#     print("NO")
#     break
# if(sorted(l1) == sorted(l2)):
#         print("YES")
# else:
#         print("NO")
    


########### 15 ################
# l1 = input()
# for i in l1:
#     if l1.count(i)==1:
#         print(i)
#         return 
# else:
#     print("None")

####################### 16 ##############
# l = input()
# l1 = list(l)
# i = 0
# j = len(l1) - 1
# ans = "aeiouAEIOU" 
# while i < j:
#     if l1[i] in ans and l1[j] in ans:
#         l1[i], l1[j] = l1[j], l1[i]
#         i += 1
#         j -= 1
#     elif l1[i] not in ans:
#         i += 1
#     else:
#         j -= 1
# print("".join(l1))

################## 17 ##################
# l1 = input()
# k = int(input())
# lower = "abcdefghijklmnopqrstuvwxyz"
# upper="ABCDEFGHIJKLMNOPQRSTUVWXYZ"
# result = ""
# for i in l1:
#     if i in lower:
#         idx = lower.index(i)
#         result+=lower[(idx+k)%26]
#     elif i in upper:
#         idx = upper.index(i)
#         result+=upper[(idx+k)%26]
#     else:
#         result+=i
# print(result)
    
###################### 18 ######################
# l1 = list(map(str,input().split()))
# print(l1)
# ans = 0
# new_string = ""
# for i in l1:
#     cnt = len(i)
#     if(ans<cnt):
#         ans = cnt
#         new_string =i
# print(new_string)

###################### 19 ###################
# l1 = input()
# l2= input()
# cnt=0
# for i in range(0,len(l1)):
#     if l1[i:i+len(l2)]==l2:
#         cnt+=1
# print(cnt)

#################### 21 #################3
# l1 = int(input())
# list1 = list(map(int,input().split()))
# l2 = int(input())
# list2 = list(map(int,input().split()))
# common = sorted(set(list1)  & set(list2))
# if common:
#     print(*common)
# else:
#     print(-1)
    
######################## 22 ################
# l1 = int(input())
# list1 = set(map(int,input().split()))
# l2 = int(input())
# list2 = set(map(int,input().split()))
# #c = list1.difference(list2)
# c = list1-list2
# print(*sorted(c)) if len(c)>0 else print(-1)

########################## 23 ###################
# n = int(input())
# l1 = set(map(int,input().split()))
# n2 = int(input())
# l2 = set(map(int,input().split()))
# p = l1^l2
# if p:
#     print(*p)
# else:
#     print(-1)

##################### 24 ###############
# n1 = int(input())
# l1 = set(map(int,input().split()))
# n2 = int(input())
# l2 = set(map(int,input().split()))

# print("YES") if (l1.issubset(l2))  else print("NO") 

##################### 25 ##################
# n1 = int(input())
# l1 = set(map(int,input().split()))
# n2 = int(input())
# l2 = set(map(int,input().split()))
# n3 = int(input())
# l3 = set(map(int,input().split()))
# c = l1| l2 | l3
# print(len(c))

##################### 26 ##############
# m,n = input().split()
# l2 = set(map(int,input().split()))
# c = list(l2)
# c.sort()
# d = []
# for i in range(1,int(n)+1):
#     if i not in c:
#         d.append(i)
# print(*d) if len(d) > 0 else print(-1)

####################### 27 ##################
# n1 = int(input())
# l1 = list(map(int,input().split()))
# l2 =[]
# for i in l1:
#     if l1.count(i) >1:
#         l2.append(i)
# l3 = list(set(l2))
# l3.sort()
# print(*l3) if len(l3)>0 else print(-1)

########################## 28 ##################
# l1 = set(list(input()))
# l2 = set(list(input()))
# c = l1^l2
# d = list(c)
# d.sort()
# if d:
#     print("".join(d))
# else:
#     print(-1)

###################### 29 ################
# n1 = int(input())
# l1 = set(map(int,input().split()))
# n2 = int(input())
# l2 = set(map(int,input().split()))
# n3 = int(input())
# l3 = set(map(int,input().split()))

 
# if c:
#     print(c)
# else:
#     print(0)







# l1 = input()
# d = {}
# cnt =1
# for i in l1:
#     if i in d:
#         cnt+=1
#         d[i] = cnt
#     else:
#         cnt = 1
#         d[i] = cnt
# c = ""
# for  key,value in d.items():
#     c+=str(key)
#     c+=str(value)
# print(c)
   
   
########################### 32 ##################
# n = int(input())
# i = 0
# l1 = []
# while i < n:
#     l1.append(tuple(map(int ,input().split())))
#     i+=1
# l1.sort(key=lambda order:(order[1],order[0]))
# for a,b in l1:
#     print(a, b)

# ########################## 33 ##################
# n = int(input())
# l1 = []
# i = 0
# ans =-1
# while(i<n):
#     l1.append(tuple(map(int,input().split())))
#     i+=1

# ans = min(l1,key=lambda p: p[0]**2 + p[1]**2)
# print(*ans)

########################### 34 ###################
# n = int(input())
# l1 = list(map(int,input().split()))
# target = int(input())
# cnt =0
# if target in l1:
#     cnt = l1.count(target)
#     frst_idx = l1.index(target)
#     last_idx = -1
#     for i in range(len(l1)-1,0,-1):
#        if l1[i] == target:
#         last_idx = i
#         break
#     print(cnt,frst_idx,last_idx)
# else:
#     print(cnt,-1,-1)

######################### 35 ###################
# n = int(input())
# l1 = list(map(int,input().split()))
# n2 = int(input())
# l2 = list(map(int,input().split()))
# target = int(input())
# l3 = []
# l3.extend(l1)
# l3.extend(l2)
# i = 0
# l4 = []
# while i<target:
#     l4.extend(l3)
#     i+=1
# print(*l4)

########################## 36 ##################
# n = int(input())
# i = 0
# l1 = []
# while(i<n):
#     a,b = map(int,input().split())
#     l1.append((a,b))
#     i+=1
# l1.sort()
# merged = []  
# for start, end  in l1:
#     if not merged or start > merged[-1][1]:
#         merged.append((start,end))
#     else:
#         merged[-1] = (merged[-1][0],max(merged[-1][1],end))
# print(merged)

############### 1 - Balanced Score Analyzer ################
# size = int(input())
# l1 = list(map(int,input().split()))
# l1.sort
# low = l1[0]
# high = l1[-1]
# Check = "Yes" if (high - low)<=20  else "No"
# sum = 0
# cnt =0
# for i in l1:
#   sum+=i
# Avg =sum/len(l1)
# for i in l1:
#   if i > Avg:
#     cnt+=1
# print(f"Averages: {Avg:.2f}")
# print("Balanced:",Check,",",cnt)

########################### Smart Number Classifier ################
# size = int(input())
# l1 = list(map(int,input().split()))
# cnt = 0
# for i in l1:
#   if (i%3==0 and i%5!=0) or (i%5==0 and i%3!=0):
#     cnt+=1
  
# l1.sort()
# c = l1[-1]
# for i in range(len(l1)-1,0,-1):
#   if (l1[i]%3==0 and l1[i]%5!=0) or (l1[i]%5==0 and l1[i]%3!=0):
#       s_p = l1[i]
#       break
# print("Special Numbers:",cnt)
# print("Largest Special:",s_p)
    
################ Aleternative Expension Anaylzes ################
# size = int(input())
# l1 = list(map(int,input().strip().split()))
# Sum =0
# for i in range(0,len(l1)):
#   if i%2 != 0:
#     Sum-=l1[i]
    
#   else:
#     Sum+=l1[i]

# print("Balance:", Sum)
# if Sum>0:
#   print("Status:","Positive")
# elif Sum<0:
#   print("Status:","Negative")
# else:
#   print("Status:","Zero")

############################ Unique Shopping Counter ##################
# size = int(input())
# l1 = list(map(int,input().strip().split()))
# l2 = set(l1)
# ans =-1
# l1.sort()
# for i in sorted(l2):
#   c = l1.count(i)
#   if c > ans:
#     ans = max(ans,c)
#     a_1 = i
# print("Unique Products",len(l2))
# print("Most Frequent",a_1)

######################### Password Strength Counter ############
# password =input().strip()
# cnt  = 0
# if len(password) >=8:
#   cnt+=1
# for i in password:
#   if i.isdigit():
#     cnt+=1
#     break
# for i in password:
#   if i.islower():
#     cnt+=1
#     break
# for i in password:
#   if i.isupper():
#     cnt+=1
#     break
  
# print(f"Satisfied: {cnt}")

# if cnt>=4:
#   print(f"Strength: Strong")
# elif cnt >=2 :
#   print(f"Strength: Medium")
# else:
#   print(f"Strength: Weak")
  
  
############################ Sales Target Analyzer ##############
# target = int(input().strip())
# l1 = list(map(int,input().split()))
# sum =0

# for i in l1:
#   sum += i
# print(F"Total Sales: {sum}")
# percent = (sum/target)*100
# if sum >= target:
#   print(f"Achievement: Yes, Percentage: {percent:.2f}")
# else:
#    print(f"Achievement: No, Percentage: {percent:.2f}")
  
########################### Sentence Vowel Analyzer ##############
# target = input().strip()
# l = ["a","e","i","o","u"]
# cnt = 0
# for i in target:
#   if i in l:
#     cnt+=1
# print(f"Vowels: {cnt}")
# c =0
# ans = 0
# s =''
# for i in l:
#   c = target.count(i)
#   if c>ans:
#     ans = c
#     s += i
# print(f"Most Frequent: {s}")
############################## 8 Delivery Priorty Analyzer ###############
# size = int(input())
# str = list(map(str,input().split()))
# d = {}
# max_distance =0
# urgent_delevery = 0
# for i in str:
#   key,values = i.split(":")
#   d[key] = int(values)
#   distance = int(values)
#   if (key=="High" or key == "Medium") and (int(values) >20):
#     urgent_delevery +=1
    
#     if distance > max_distance:
#       distance = max_distance
# print("Urgent Deliveries:" ,urgent_delevery)
# print("Maximum Urgent Distance:" ,max_distance)
      
############### Scholarship Rank Analyzer ################


  
  
    
  
  


  
#################### 40 - Final Bill Optimizer ##############
# size = int(input())
# d = list(map(int ,input().strip().split()))
# money = [d[i] for i in range(0,len(d),2)]
# multiply = [d[i] for i in range(1,len(d),2)]
# sum =0
# for i in range(0,len(money)):
#     sum+=money[i]*multiply[i]
# dis_amount = sum
# if dis_amount >=5000:
#   dis_amount = sum*0.90
#   if dis_amount>=5000:
#     dis_amount = dis_amount*0.95
# elif dis_amount <=3000:
#   dis_amount +=100
  
# print(f"Final Bill: {dis_amount:.2f}")
# if sum < dis_amount:
#    print(f"Free Delivery: No")
# else:
#    print(f"Free Delivery: Yes")

################################ 39- Password Character Diversity Analyzer ################
# password = input().strip()
# cnt =0
# for i in password:
#   if i.isupper():
#     cnt+=1
#     break
# for i in password:
#   if i.islower():
#     cnt+=1
#     break
# for i in password:
#   if i.isdigit():
#     cnt+=1
#     break
# for i in password:
#   if i in "!@$#%^&*":
#     cnt+=1
#     break
# print(f"Character Types:{cnt}")
# if cnt >=4:
#   print(f"Diverse: Yes")
# else:
#   print(f"Diverse: No")

################################# 38 - Shopping Basket Threshold Analyzer #########################
# size = int(input())
# l1 = list(map(int,input().strip().split()))
# cnt = 0
# sum =0

# for i in l1:
#   if i>1000:
#     cnt+=1
# for i in l1:
#   sum+=i
# if cnt>0:
#   percentage = (cnt/size)*100
# else:
#   percentage =0
  
# print(f"Expensive Items: {cnt}")
# print(f"Percentage: {percentage:.2f}")

################################## 37 - Dictionary Score Analyzer #######################
# size = int(input())
# l1 = input().split()
# d ={}
# for item in l1:
#   key,values = item.split(":")
#   d[key] = int(values)
# cnt =0
# sum =0
# for _ ,values in d.items():
#   sum+=values
#   cnt+=1
# Avg = sum/cnt
# c = 0
# ans =0
# name= ""
# for key,values in d.items():
#   c = values
#   if c>ans:
#     name = key
#     ans = values
# print(f"Average: {Avg:.2f}")
# print(f"Top Student:{name}, Score:{ans}")


################################## 36 - Smart Queue Analyzer #################################33
# size = int(input())
# l1 = list(map(int,input().strip().split()))
# cnt =0
# sum =0

# for i in l1:
#   sum+=i
#   if i>10:
#     cnt+=1

# l1.sort()
# ans = l1[-1]
# print(f"Slow Customer: {cnt}")
# print(f"Percentage:{(cnt/size)*100:.2f}, Longest: {ans}")

################################ 35 - Common Character Analyzer ################
# l1 =input().strip()
# l2 =input().strip()
# c1 = set([i for i in l1])
# c2 = set([i for i in l2])
# p = c1.intersection(c2)

# print(f"Common Characters: {len(c1.intersection(c2))}")
# print(f"Characters: {"".join(sorted(p))}")


############################ 34 - Bank Balance Analyzer #####################
# size = int(input())
# list = map(int,input().split())
# cnt =0
# sum =0
# for i in list:
#   if i<-5000:
#     cnt+=1
#   sum+=i


# print(f"Final Balance: {size+sum}")
# print(f"Large Withrawals: {cnt}")


######################### Product Code Analyzer #########
# password = input().strip()
# cnt =0
# up_le =3
# for i in password:
#   if i.isdigit():
#     cnt+=1
#   elif i.isupper():
#     up_le -=1
# if up_le==0:
#   print(f"Valid: Yes")
# else:
#   print(f"Valid: No")
# print(f"Digits: {cnt}")
############## 31 - Voting Eligibilty Analyzer ###############
# size = int(input())
# l1 = list(map(int,input().split()))
# cnt =0
# for i in l1:
#   if i>=18:
#     cnt+=1
# print(f"Eligible: {cnt}")
# print(f"Percentage: {(cnt/size)*100:.2f}")
############## 30 - Number Digit Analyzer ##############
# s = input().strip()
# e_d = 0
# e_c =0
# o_d=0
# o_c = 0
# for i in s:
#   if i.isdigit():
#     if int(i)%2==0:
#       e_d +=1
#       e_c += int(i)
#     else:
#       o_d += 1
#       o_c +=int(i)
# print(f"Digit Sum:{(o_c)+(e_c)},Even Digits: {e_d}")
# if e_c == o_c:
#   print(f"Balanced: Yes")
# else:
#   print(f"Balanced: No")

############################### 29 - Expense Category Analyzer ################
# size = int(input())
# s = list(map(str,input().split()))
# d = {}
# for i in s:
#   key,values = i.split(":")
#   if key not in d:
#    d[key] = int(values)
#   else:
#     d[key] += int(values) 
# cnt =0
# for key,_ in d.items():
#   cnt+=1
# h = ''
# c = 0
# ans = 0
# for key,values in d.items():
#   c = values
#   if c>ans:
#     h= str(key)
#     ans = values
# print(f"Categories:{cnt}")
# print(f"Highest Category: {h},Amount: {ans}")

#################### 28 -Consecutive Difference #######################
# size = int(input())
# l1 = list(map(int,input().split()))

# c = 0
# ans = 0
# for i in range(1,len(l1)):
#   c =abs( -l1[i-1] + l1[i])
#   if c>ans:
#     ans = c

# print(f"Largest Difference: {ans}")
# if ans<=5:
#   print(f"Smooth: Yes")
# else:
#   print(f"Smooth: No")
########################## 26 - Employee Salary Band Anlyzer ###################
# size = int(input())
# l1 = list(map(int,input().split()))
# Junior =0
# Mid =0
# Senior = 0
# Executive = 0
# for i in l1:
#   if i<30000:
#     Junior+=1
#   elif i>=30000 and i<=59999:
#     Mid+=1
#   elif i>=60000 and i<=99999:
#     Senior+=1
#   else:
#     Executive+=1
# print(f"Junior {Junior} Mid {Mid} Senior {Senior} Executive {Executive}")
# l1.sort()
# print(f"Highest Salary: {l1[-1]}")
  
################## 25 - Smart Even-Odd Analyzer ################
# size = int(input())
# l1 = list(map(int,input().split()))
# sum = 0
# e_d = 0
# e_c = 0
# o_c = 0
# o_d = 0
# for i in l1:
#   if i%2==0:
#     e_d+=1
#     e_c +=i
#   else:
#     o_d +=1
#     o_c +=i
# print(f"Even Sum: {e_c},Odd Sum: {o_c}")
# if o_d>e_d:
#    print(f"Large Group: Odd")
# else:
#   print(f"Large Group: Even")

################ 24 - Prime Position Analyze ###############
# size = int(input())
# l1 = list(map(int,input().split()))
# cnt =0
# total =0
# for  i in range(len(l1)):
#   ### firstly we check the prime position
#   position = i+1
#   if position>=2:
#     for j in range(2,position):
#       if position%j==0:
#         break
#     else:
#       total += l1[i]
        
#         ####### ab jo prime position li h us position par value  prime h ya nhi
#       value = l1[i]
    
#       if value>=2:
#         for j in range(2,value):
#           if value%j==0:
#            break
#         else:
#           cnt+=1
# print(f"Prime Position Sum{total}")
# print(f"Prime Values: {cnt}")

############### Library Fine Calculator #################
# number = int(input())
# Fine = 0
# if number <= 5:
#   Fine += number*2
# elif number<=10 and number>5:
#   Sum = number - 5
#   Fine += 10
#   Fine += Sum*5
# elif number<=20 and number>10:
#   Sum  = number - 10
#   Fine+=35
#   Fine += Sum*10  
# print("Fine",Fine)
# if Fine>=50:
#   print(f"Status: Blocked")
# else:
#   print(f"Status: Normal")

####################### 22 Login Attempt Analyzer ##############
# l1 = list(map(str,input().strip().split()))
# cnt = 0
# F = 0
# for i in l1:
#   if i == "F":
#     cnt+=1
#   else:
#     F = max(cnt,F)
#     cnt = 0
# cnt = 0
# S = 0
# ans =0
# for j in l1:
#   if i == "S":
#     cnt+=1
#   else:
#     S = max(cnt,S)
#     cnt=0
# ans = max(F,S)
# print(f"Longest Failure Streak: {ans}")
# if ans >=3:
#   print(f"Account Locked: Yes")
# else:
#   print(f"Account Locked: No")
    
    
################## 21 - Pair Sum Analyzer ##########
# size,target = map(int,input().split())
# l1 = list(map(int,input().split()))
# V_P = 0
# U_E = 0
# for i in range(1,len(l1),2):
#   if l1[i-1] + l1[i] == target:
#     V_P +=1
#   else:
#     U_E += 1
# print(f"Valid Pairs: {V_P}")
# if size%2==0:
#   print(f"Unpaired Elements: {U_E}")
# else:
#   print(f"Unpaired Elements: {U_E+1}")

##################### Budget Violation Analyzer ################
# size = int(input())
# l1 = list(map(int,input().split()))
# points = 0
# for i in l1:
#   if i>=90:
#     points+=3
#   elif i>=75 and i<=89:
#     points+=2
#   elif i>=60 and i<=74:
#     points+=1
#   else:
#     points+=0
# print(f"Total Points: {points}")
# if points >= 5:
#   print(f"Scholarshinp: Yes")
# else:
#   print(f"Scholarship: No")

################# 10 - Smart Discount Calculator #################
# Money , First_customer = map(str,input().split())
# Money = int(Money)

# if Money < 1000:
#   Discount = 0
# elif Money <=4999:
#   Discount = Money*0.10
# elif Money <=9999:
#   Discount = Money * 0.20
# elif Money >=10000 :
#   Discount = Money*0.30

# if First_customer=='Yes':
#   Discount = Discount + (Money - Discount)*0.05
  
# print(Discount)
# print(Money-Discount)

######################### 11 - Running Maxium Analyzer ################
# size = int(input())
# l1 = list(map(int,input().split()))
# sum = 0
# cnt = 0
# ans = 0
# for i in l1:
#   sum = i
#   if sum >ans:
#     ans  = sum
#     cnt+=1
# print(f"New Maxiums: {cnt}")
# print(f"Final Maxium: {ans}")

    

