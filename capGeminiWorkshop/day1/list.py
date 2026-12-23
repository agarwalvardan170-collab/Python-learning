# team_a = ["Aarav" , "Bhavna"]
# team_b = ["Chirag","Deepika"]
# full_team = team_a + team_b
# attendence =[]
# for i in range(5):
#   attendence.append("p")
# print(attendence)
# print("Chirag" in full_team)
# print("Esha" in full_team)

# scores = [33,34,35,36]
# backup = scores.copy()
# print(backup)
# scores.sort()
# print(backup)
# scores.reverse()
# print(backup)
# seating_grid = [[101,102,103],[201,202,203],[301,302,303]]
# flat = [seat for row in seating_grid for seat in row if seat%2==0]
# print(flat)

# email = "vardan@glau.in"
# print("Username",email[:5])
# print("Domain",email[-9:])
# print("Reversed",email[::-1])
# print("           a  b           ".strip())   

my_list = ['123', 'abc', '456', 'hello', '7']

for item in my_list:
    print(f"digit: {item.isdigit()}, alpha: {item.isalpha()}")