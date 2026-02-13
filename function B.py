#function with return keyword returns a value once you call that function
#function that adds two numbers and returns the sum
def addTwoNumbers(num1,num2):
    sum=(num1+num2)
    return sum
#calling the function and storing the return value in a variable
result=addTwoNumbers(5,6)
print("the sum is",result)

#wasy 2
print(addTwoNumbers(98,98))

#function that multiplies two numbers
def multiplyTwonumbers(a,b):
    return a*b
#calling the function
print(multiplyTwonumbers(98000,98000))
#awy two
print(multiplyTwonumbers(98000,98000))

#function that determines even or odd number
def evenOrodd(x):
    if x%2==0:
        print(x, "is even")
    else:
        print(x, "is odd")
#calling the function
evenOrodd(1)
evenOrodd(2)
evenOrodd(3)
evenOrodd(4)
evenOrodd(5)


#a function that prints student name and course
def student_info(name, course):
    return f"student name is {name}, course is {course}"
#calling the function
print(student_info("otieno", "MIT"))
# afunction that finds maximum of two numbers
def maximum(num1,num2):
    return max(num1,num2)
#calling the function
print(maximum(93,64))
