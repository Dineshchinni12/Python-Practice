import json

student = '{"name": "Dinesh", "city": "Chennai"}'

with open("output.json", "w") as file:
    json.dump(student, file)

print("successfully wrote the json file")


# with open("output.json", "r") as file:
#     data=json.load(file)
data = json.dumps('{"name": "Dinesh", "city": "Chennai"}')
print(data)