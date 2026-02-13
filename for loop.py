#for loop -used ti iterate througha sequence
#loop through a list
fruits={"mangoes","kiwi","apple","banana","oranges"}
for fruit in fruits:
    print(fruit)

#loop through a string
for x in "hello everyone, good morning":
    print(x)

for x in " welcome to my website":
    print(x)

#loop through a range
for z in range(7):
    print(z)
for a in range(93,97):
    print(a)

#break -terminates a loop
hobbies=["playing","swimming","watching movies","riding bike"]
for hobby in hobbies:
    print(hobby)
    if hobby=="riding bike":
        break