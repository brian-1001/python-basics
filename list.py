#list -a collection of items stored in one variable
#list are ordered, changeable and allow duplicates
students=["john", "mary", "lewis", "jackson", "kennedy"]
print(students)
print(type(students))
mynum=[39,89,76.78,46,99]
print(mynum)
print(type(mynum))
#list constructor lis()
mycourses=list(("html", "css", "javascript", "python", "bootstrap"))
print(mycourses)
print(type(mycourses))
#Accessing list item
print(students[1])
print(mycourses[2])
print(mycourses[-1])
#list methods len(), insert(), remove()
#len
print(len(students))
print(len(mycourses))

#append() -adds an item at the end of the list
students.append("kennedy")
print("students")

#remove() -removes an item
students.remove("jackson")
print("students")

#insert() -adds items to the given index
students.insert(1, "samuel")
print(students)

#pop(), sort()
#loop
for a in students:
    print(a)
for x in mycourses:
    print(x)


