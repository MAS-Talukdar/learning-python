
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
# age = "21"
# age_new = int(age)
# print(age_new + 1)


# ! PRACTICE 1 : PERSONAL INFORMATION
# একটি program লিখবে, যা user-এর কাছ থেকে নাম, বয়স ও পেশা নেবে এবং সুন্দরভাবে print করবে।

# name = input("Enter your name: ")
# age_collect = input("Enter your age: ")
# age = int(age_collect)
# profession = input("Enter your profession: ")

# print(name)
# print(age)
# print(profession)


# ! PRACTICE 2 : SIMPLE CALCULATOR
# দুটি সংখ্যা input নেবে এবং তাদের যোগ, বিয়োগ, গুণ ও ভাগফল দেখাবে।

# input_1 = input("Enter first number: ")
# x = int(input_1)
# input_2 = input("Enter second number: ")
# y= int(input_2)

# print(x+y)
# print(x-y)
# print(x*y)
# print(x/y)


# ! PRACTICE 3 : AGE CALCULATOR
# জন্ম সাল input নিয়ে আনুমানিক বয়স বের করবে।

# age_input = input("Enter your birth year: ")
# age = int(age_input)

# print(2026 - age)


# ! PRACTICE 4 : CELSIUS TO FAHRENHEIT

# celsius_collect = input("Tempareture on celcius: ")
# celsius = int(celsius_collect)
# math_1 = (celsius)*9
# math_2 = (math_1) /5
# fahrenheit = (math_2)+32
# print(fahrenheit)


# ! PRACTICE 5 : STUDENT INFORMATION SYSTEM

print("<---AMOLNAMA--->")

name = input("Enter your name : ")
student_id = input("Enter your studnt_id : ")
department = input("Enter your department : ")

sub_p = input("Physics:")
sub_1 = float(sub_p)
sub_c = input("Chemistry:")
sub_2 = float(sub_c)
sub_b = input("Biology:")
sub_3 = float(sub_b)

total_marks = sub_1+sub_2+sub_3
average = total_marks/3

print("<---AMOL--NAMA--->")
print(f"Student Name : {name}")
print(f"Student ID : {student_id}")
print(f"Department : {department}")
print(f"Total Marks : {total_marks}")
print(f"Average Marks : {average:.2f}") #! Focus on .2f