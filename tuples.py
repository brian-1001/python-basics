#tuples -stores multiple items in one variable
#tuples-are ordered, unchangeable and allow duplicate
cities=("nairobi", "kisumu", "eldoret", "nakuru", "mombasa")
print(cities)
print(type(cities))

#access the items using index
print(cities[0])
print(cities[2])
print(cities[3])

#len()
print(len(cities))

#loop
for city in cities:
    print(city)