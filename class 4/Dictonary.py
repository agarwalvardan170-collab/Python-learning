d = {
  "name":"value",
  "class":"python",
}
print(d["name"])
print(d["class"])

# add the key
d["college"] = "gla university"
print(d)

# methods
# 1 - keys
print(d.keys())

# 2 - values
print(d.values())

#3 - items
print(d.items())

#4 - get
print(d.get("mane"))

#5 -pop
print(d.pop("name"))
print(d)