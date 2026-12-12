
# This is a comment

x= 10
y= 5

sum=x+y
sub=x-y
mul=x*y
div=x/y

# print(sum)
# print(sub)
# print(mul)
# print(div)


age = 22
age = 23 #it's get priority. It's called dynamic typing
# print(age)


student_name= "Sufian"
# print(student_name)


name="Sufian" #string
age=21 #number int
height=1.74 #number float
is_student=True #boolean
status=None #NoneType

# print(name)
# print(type(name))
# print(age)
# print(type(age))
# print(height)
# print(type(height))
# print(is_student)
# print(type(is_student))
# print(status)
# print(type(status))


# INPUT OUTPUT
# name=input("Enter your name:") # for collect data from user # input() always return string
# print("My name is: " + name)

name="Sufian"
age=21
# print(f"My name is: {name}.") #It's called f-string
# print(f"I'm {age} years old.")

# age=input("Enter your age:")
# age=int(age) #convert to int from string --> see 2nd print
# print(f"I'm {age} years old.")
# print(age + 5)

#OPERATORS

# Operator	কাজ            Example
# +	        Addition	    10 + 5
# -	        Subtraction	    10 - 5
# 	        Multiplication	10  5   #Single star
# /	        Division	    10 / 5
# //	    Floor division	10 // 3
# %	        Modulus	        10 % 3
# 	        Power	        2  3    #Double star

#comparison
a= 10
b= 8

# print(a == b)
# print(a != b)
# print(a > b)
# print(a < b)

#logic
age = 21
is_student = True

# print(age>= 18 and is_student)
# print(age>= 18 or is_student)
# print(not is_student)


#TYPE CONVERSION
age = "21"
# age_new = int(age)
# print(age_new + 1)


#PRACTICE : CELSIUS TO FAHRENHEIT

celsius_collect = input("Tempareture on celcius: ")
celsius = int(celsius_collect)
math_1 = (celsius)*9
math_2 = (math_1) /5
fahrenheit = (math_2)+32
print(fahrenheit)