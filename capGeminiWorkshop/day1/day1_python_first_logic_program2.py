######## Loops ###################
for i in range(1,10,2):
    print(i,end=" ")
#### write a  program to find the sum of first 10 natural numbers

sum = 0
for i in range(0,11):
    sum+=i
print(sum)

######### table print ###########
n = int(input("enter the numeber"))
for i in range(1,11):
    print(f" ${n} * ${i} = ${n*i} ")
#################### factorial number ###############
fact =1
for i in range(1,n+1):
    print(i)
    fact = fact*i
print(fact)

################### power of another ##############
b = int(input("enter the length of pow"))
pow = 1
for i in range(1,b+1):
    pow = n*i
print(pow)
