#dictionaries -stores data in key value pairs
student={
    "name":"kennedy",
    "age":24,
    "city":"New York"
}
print(student)
print(type(student))

#accessing the values
print(student["name"])
print(student["city"])
print(student["age"])

#change value
student["city"] = "New York"
print(student)

#ading key value
student["course"]="fullstack software development"
print(student)

#print all keys .keys()
print(student.keys())

#all values. values()
print(student.values())

#items()
print(student.items())

#loop through keys
for key in student.keys():
    print(key)

#loop through all the values
for value in student.values():
    print(value)

#loop through all keys and values
for x,y in student.items():
    print(x,";",y)
