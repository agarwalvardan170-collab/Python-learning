# tuple1= (("aman","23-oct"),("neha","21-oct"))
# for i in tuple1:
#   print(f"{i[0]} was born on {i[1]}")
# str1 = "nikhil srivastava"
# print(str1[-4:])
# days = ("mon","tue","wed","thu","fri","sat")
# print(days[2])
# tup = (1,2,3,4)
# l1 = list(tup)
# l1[0]= 5
# tup =tuple(l1)
# print(tup)
# tup = (3,4,5,6)
# tup1 = (4,5,6)
# print(tup+tup1*4)
# print(tup+tup1)
# print(2 in tup)
# contacts = ("aman","nisthan","shreya","vishal")
# friends = ["aman","neha","jatin","vishal"]
# # for i in contacts:
# #   print(i in friends)
# print([friend for friend in contacts if friend in friends])
# print([f"{c} is a friend" if c in friends else f"{c} is not friend" for c in contacts])

# strs = ('aaa','aabaa','abc','aabb','aca')
# print([i if i==i[::-1] else "is not pailindrom" for i in strs ])

# schedule = (
#   ("hac",10),
#   ("qui",12),
#   ("robo",15),
# )
# c =[]
# print('|'.join([i[0] for i in schedule  if i[1] > 10]))

# tup =('nikhil','amit','nishita','vishal')
# print([len(i) for i in tup if len(i) == max(tuple([len(x) for x in tup]))])

# imp= (("nikhil",20000),("neha",12000),("jatin",15000))
# print(sorted(tuple([i for i in imp ]),key=lambda x:x[1]))

# s = [1,2,5,3,4,1,2]
# c = []
# for i in s:
#   if i in c:
#     print(i)
#     break
#   c.append(i)

# hockey_players = {
#     "Manpreet Singh",
#     "Harmanpreet Singh",
#     "PR Sreejesh",
#     "Hardik Singh",
#     "Mandeep Singh",
#     "Amit Rohidas",
#     "Abhishek",
#     "Dilpreet Singh"
# }

# football_players = {
#     "Lionel Messi",
#     "Cristiano Ronaldo",
#     "Neymar",
#     "Kylian Mbappe",
#     "Erling Haaland",
#     "Sunil Chhetri",
#     "Manpreet Singh",
#     "Hardik Singh"
# }

# # # print(hockey_players.intersection(football_players))
# # print(hockey_players.difference(football_players))
# # print(len(football_players.union(hockey_players)))
# print(len(hockey_players^football_players))

# hockey_players = {
#     "Manpreet Singh",
#     "Harmanpreet Singh",
#     "PR Sreejesh",
#     "Hardik Singh",
#     "Mandeep Singh",
#     "Amit Rohidas",
#     "Abhishek",
#     "Dilpreet Singh"
# }

# football_players = {
#     "Lionel Messi",
#     "Cristiano Ronaldo",
#     "Neymar",
#     "Kylian Mbappe",
#     "Erling Haaland",
#     "Sunil Chhetri",
#     "Manpreet Singh",
#     "Hardik Singh"
# }

# cricket_players = {
#     "Virat Kohli",
#     "Rohit Sharma",
#     "MS Dhoni",
#     "Sachin Tendulkar",
#     "Jasprit Bumrah",
#     "Hardik Pandya",
#     "Ravindra Jadeja",
#     "Shubman Gill",
#     "KL Rahul",
#     "Suryakumar Yadav",
#     "Babar Azam",
#     "Kane Williamson",
#     "Joe Root",
#     "Ben Stokes",
#     "Steve Smith"
# }

# user = input("enter the name")
# employees = [
#     "Amit",
#     "Rahul",
#     "Priya",
#     "Neha",
#     "Vikas",
#     "Sneha",
#     "Arjun",
#     "Kavita",
#     "Rohit",
#     "Pooja"
# ]

# salaries = [
#     45000,
#     55000,
#     60000,
#     40000,
#     75000,
#     50000,
#     85000,
#     65000,
#     70000,
#     48000
# ]
# cnt =0
# for i in range(0,len(employees)):
#   if  employees[i] == user:
#     cnt = i
# print(salaries[cnt])

nums=[1,2,3,1,2,1,2,1,2,3,2,1,1,2,1,2,3,1,2,1,1,1,2,3,1]
# cnt = 0
# ans =0
# index =-1
# for i in range(0,len(nums)):
#   cnt = max(cnt,nums.count(nums[i]))
#   if cnt>ans:
#     ans =cnt
#     index =nums[i]
# print(index)
# print(ans)



# d = {}
# for i in nums:
#   if i in d.keys():
#     d[i] = d[i] + 1
#   else:
#     d[i] = 1

# max_value = 0
# max_key = 0
# for k,v  in d.items():
#   if d[k]>max_value:
#     max_key = k
#     max_value = d[k]
# print(max_key)

# a = [1,2,[5,6,[7,8]],[4,5]]

# def flatten(arr):
#   ans = []
#   for i in arr:
#     if isinstance(i, list):
#       ans.extend(flatten(i))
#     else:
#       ans.append(i)
#   return ans
      
# print(flatten(a))


    