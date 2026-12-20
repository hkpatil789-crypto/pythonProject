import json

# with open("demo.json") as file:

file = open("demo.json","r")
    
data = json.load(file)

print(data["name"])
print(data["age"])
