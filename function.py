#function -performs a specific task
# def function():
  #block of codes
#creating a function
from intro import first_name


def greet():
    print("hello good morning")
#calling the function
greet()
greet()

#another function
def demo():
    print("hello world, THIS IS A PYHTON FUNCTION")
#calling the function
demo()
demo()

#function with parameters
def greetings(first_name):
    print("hello goodmorning", first_name)
#calling the function
greetings("jane")
greetings("kennedy")

#function with multiple parameters
def chrome(name, age, city, country):
    print(f"hello {name},you are{age} years old,you are from {city}, {country}")
#calling the function
chrome(name="jane", age=22, city="New York", country="USA")
chrome(name="kennedy", age=24, city="Washington DC", country="USA")

#functions that calculate the area of a rectangle
def areaOfReactangle(l,w):
    area=l*w
    print(f"area OfRectangle with lenght{l} and width{w} {area}")
#calling the function
areaOfReactangle(10,20)
areaOfReactangle(30,40)

#function that calculates area of a circle - 3.14*r*r
def areaofCircle(radius, r):
    area=3.14*r*r
    print(f"area OfCircle with radius {radius} and radius {r} are {area}")
#calling the function
areaofCircle(10,5)
areaofCircle(11,12)
areaofCircle(13,14)
areaofCircle(15,16)
areaofCircle(17,18)

def areaofcircle(r):
    area=3.14*r*r
    print(f"area OfCircle with radius {r} is {area}")
#calling the function
areaofcircle(10)
areaofcircle(11)
areaofcircle(12)
areaofcircle(13)
areaofcircle(14)
areaofcircle(15)

