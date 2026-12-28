m = round(3.14367, 1)
print(m)
list_name = ["samia", "ali"]
list_name.append(6)
print(list_name)

categories = [
    "Concert",
    "Food Festival",
    "Concert",
    "Fun Run",
    "Concert",
    "Night Market",
]
categories.count("Concert")
categories.count("Food Festival")
fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
newlist = []

for x in fruits:
  if "a" in x:
    newlist.append(x)

print(newlist)

fruits = ["apple", "banana", "cherry", "kiwi", "mango" , "ananas"]

newlist = [x for x in fruits if "a" in x]

print(newlist)
print("Hello World")

print("I am learning Python")

print(10 + 20)