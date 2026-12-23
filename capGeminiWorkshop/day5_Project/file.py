import json
with open("employees.json", "r") as file:
    employees = json.load(file)
for e in employees:
    print(e["ename"]+"   "+str(e["salary"])+"   "+e["designation"])

employees[-1]["salary"]=92000
employees[-2]["salary"]=70000
with open("employees.json", "w") as file:
    json.dump(employees, file, indent=4)