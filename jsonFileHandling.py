import json

student = {
    "name": "dinesh",
    "age" : 21,
    "marks" : 80
}

with open("output.json", "w") as file:
    json.dump(student, file)

print("successfully wrote the json file")


with open("output.json", "r") as file:
    data=json.load(file)

print(data)