#try ..except
"""
try:
   #block of code that might ca use an error
except:
     #code that runs if error happen
"""
try:
    num=int(input("enter a number"))
    print(20/num)
except ZeroDivisionError:
    print("you cannot divide a number by zero ")

#file found
try:
    x=open('abcd.txt','r')
    print(x.read())
except FileNotFoundError:
    print("file not found")
