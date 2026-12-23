
# def fact(n):
#   if(n==1):
#     return 1
 
#   return n*fact(n-1)
# print(fact(5))
# def square(n):
#   return n*n
# # lam  = lambda x:x*x
# # print =(lam(6))
# square = lambda x,y: x if x>y else y
# print(square(4,5))

# addition = lambda x,y:x+y
# subtract = lambda x,y:x-y
# multiply = lambda x,y:x*y
# division = lambda x,y:x//y
# print(division(addition(5,10),3))

######### map #################
from functools import reduce


arr=[3,4,5,6]
# print(list( map(lambda x:x+x , arr)))

# brr = [1,4,2,5,6,8,9]
# print(list(map(lambda x: "even" if x%2==0 else "odd",brr)))
# crr =["nikhil SrivaStav","nishtha gupta","amit arora","neha sahdev"]
# print(list(map(lambda x: x[0:1].upper() +"." +x[x.index(" ")+1:].capitalize(),crr)))
# crr=["subhash kumar srivastava","nishtha aman gupta","amit kumar nagpal","neha ramdev sahdev"]
# print(list(map(lambda x:x[0:1].upper()+"."+x[x.index(" ")+1]+"."+x[],crr)))
# arr=[3,4,5,6]
# # print(reduce(lambda x ,y :x if x>y else y,arr,0))
# print(list(map(lambda x:x*2,list(filter(lambda x:x%2==0,arr)))))
# print(reduce(lambda result,cotainer : result +cotainer,list(map(lambda x:x**x,list(filter(lambda x:x%2==0,arr)))),0))


employees = [
    (101, "Amit", 85000, "CEO", None, "Management"),
    (102, "Rahul", 70000, "CTO", 101, "IT"),
    (103, "Priya", 65000, "CFO", 101, "Finance"),
    (104, "Neha", 55000, "HR Manager", 101, "HR"),
    (105, "Karan", 60000, "IT Manager", 102, "IT"),
    (106, "Sneha", 45000, "Developer", 105, "IT"),
    (107, "Rohit", 40000, "Developer", 105, "IT"),
    (108, "Pooja", 50000, "Data Analyst", 102, "IT"),
    (109, "Vikas", 48000, "Accountant", 103, "Finance"),
    (110, "Anjali", 42000, "Accountant", 103, "Finance"),
    (111, "Meena", 38000, "HR Executive", 104, "HR"),
    (112, "Arjun", 35000, "HR Executive", 104, "HR"),
    (113, "Sahil", 52000, "Marketing Manager", 101, "Marketing"),
    (114, "Divya", 32000, "Marketing Executive", 113, "Marketing"),
    (115, "Varun", 30000, "Marketing Executive", 113, "Marketing")
]
# print(list(filter(lambda x:x[5]=="IT",employees)))
# print()
# print(reduce(lambda result , content : result +content ,list(map(lambda x:x[2],list(filter(lambda x:x[5]=="IT",employees)))),0))
# print(list(filter(lambda x:x[1]>="Neha",employees)))
# print(list(map(lambda x:x[1],list(filter(lambda x:x[1]>="Neha",employees)))))

# def master(n):
#   if n==1 or n==2:
#     return 1
#   master(n-1)
#   print(n)
#   master(n-2)
# master(5)

# def sum2(arr,i,sum1):
#   if i==len(arr):
#     return sum1
#   if sum1<arr[i]:
#     sum1=arr[i]
#   return sum2(arr,i+1,sum1)
  

# arr=[1,1,5,1,1]
# c=sum2(arr,0,arr[0])
# print(c)
  
# def reverse(text, i=0):
#   if i == len(text):
#     return ""
#   return reverse(text, i + 1) + text[i]

# def reverse(char1,i=0):
#   char1 = list(char1)
#   if i==len(char1)/2:
#     return "".join(char1)
#   char1[i] , char1[len(char1)-i-1] = char1[len(char1)-i-1] , char1[i]
#   return reverse(char1,i+1)
# print(reverse("aacc"))
    

# def fib(n):
#     if n==0:
#         return 0
#     if n==1:
#         return 1
#     return fib(n-1)+fib(n-2)
# print(fib(6))

# d = {}
# def fiboo_better(n):
#     if n in d.keys():
#         return d[n]
#     if n==1 or n==2:
#         d[n] = 1
#         return 1
#     x = fiboo_better(n-1)+fiboo_better(n-2)
#     d[n] = x
#     return x
# print(fiboo_better(6))

# def pailindrom(str,i,j):
#     if i>=j:
#         return "pailindrom"
#     if str[i]!=str[j]:
#         return "not a pailindrom"
#     return pailindrom(str,i+1,j-1)
# c ="acca"
# print(pailindrom(c,0,len(c)-1))
def binary_search(arr,target,s,e):
    mid = s+(e-s)//2
    if s>=e:
        return -1
    if arr[mid]==target:
        return mid
    elif arr[mid]>target:
        return binary_search(arr,target,s,mid-1)
    else:
        return binary_search(arr,target,mid+1,e)
arr=[2,4,7,9,11,13,15,21,33, 37, 45]
print(binary_search(arr,21,0,len(arr)-1))
    