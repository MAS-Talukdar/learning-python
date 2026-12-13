# if condition:
    # execute when conditin is true


# age = 20
# if age>18:
    # print("Your are an adult.")


# age = int(input("Enter your age: "))
# # age = int(age_collect)
# if age>=18:
#     print("You are an adult.")
# else:
#     print("You are a minor")


# marks = int(input("Enter your marks: "))

# if marks>= 80:
#     print("A+")
# elif marks>= 70:
#     print("A")
# elif marks>= 60:
#     print("B")
# elif marks>= 50:
#     print("C")
# elif marks>= 40:
#     print("D")
# elif marks>= 33:
#     print("E")
# else:
#     print("F")


# age = 25
# is_bangladeshi = False

# if age>=18:
#     if is_bangladeshi:
#         print("You are a voter")
#     else:
#         print("Foreigner can not make vote")
# else:
#     print("Something wrong")


# age = 21
# has_id = True

# if age>=18 and has_id:
#     print("Access allow")
# else:
#     print("Access denied")

# if age>=18 or has_id:
#     print("Access allow")
# else:
#     print("Access denied")

# is_logged = False
# if not is_logged: #this condition is true
#     print("Please Login")
# else:
#     print("You are logged")


# ! For Loop = multiple printing
# for i in range(5):
#     print(i)

# for i in range(1 , 5): # 1 starting point (with 1), 5 ending point
#     print(i)

# for i in range(1 , 12 , 3): # 1 starting point (with 1), 12 ending point, 3 step
#     print(i)


# ! While Loop = যতক্ষণ condition True থাকবে, ততক্ষণ loop চলবে।

# count = 1
# while count<5: # without 5
#     print(count)
#     count+=1 # incresing by +1

# count = 1
# while count<=5: #With 5
#     print(count)
#     count+=1

#  break, continue, pass statement

# Loop সম্পূর্ণ বন্ধ করতে break ব্যবহার করা হয়।
# বর্তমান iteration বাদ দিয়ে পরবর্তী iteration-এ চলে যায়।
# pass হলো একটি placeholder statement। এটি execute হলেও কিছু করে না। এটি তখন কাজে লাগে, যখন এখনো কোনো code লিখতে চাওনি, কিন্তু syntax structure প্রস্তুত রাখতে চাও।

# for i in range(1,10):
#     if i == 5:
#         break
#     print(i)

# for i in range(1,10):
#     if i == 5:
#         continue
#     print(i)

# for i in range(1,10):
#     if i == 5:
#         pass
#     print(i)


# ! Nested Loops

# for i in range(1, 5):
#     for j in range (1,5): #প্রতিবার Outer Loop চলার সময় Inner Loop সম্পূর্ণ ৫ বার চলবে।
#         print(i,j)

# Pattern programming

# for i in range (1,6):
#     print("*" * i)

# for i in range (5,0, -1):
#     print("*" * i)

# for i in range(1, 6):

#     for j in range(1, 6):

#         print(j, end=" ")

#     print()

# print(j, end=" ") কী করে?
# সাধারণত Python-এর print() প্রতিবার নতুন লাইনে চলে যায়।
# এখানে end=" " ব্যবহারের কারণে প্রতিটি সংখ্যা একই লাইনে একটি Space দিয়ে প্রিন্ট হবে।
# print() কেন ব্যবহার করা হয়েছে?
# এটি একটি ফাঁকা লাইন তৈরি করে।
# অর্থাৎ Inner Loop শেষ হওয়ার পর নতুন লাইনে চলে যায়।
# এর ফলে পরবর্তী Outer Loop-এর সংখ্যাগুলো নতুন লাইনে প্রিন্ট হয়।


# ! Challenge 1 — Even or Odd
# ! একটি সংখ্যা input নিয়ে সেটি Even নাকি Odd বের করো।

number = int(input("Enter a number: "))
math = number % 2
if math == 0:
    print("Even")
else:
    print("Odd")

# !Challenge 2 — Positive, Negative or Zero
# !একটি সংখ্যা input নিয়ে সেটি Positive, Negative নাকি Zero তা নির্ণয় করো।

number = int(input("Enter a number: "))
if number>0:
    print("Positive")
elif number<0:
    print("Negative")
else:
    print("Zero")

# ! Challenge 3 — Multiplication Table
# ! User-এর কাছ থেকে একটি সংখ্যা নিয়ে তার 1 থেকে 10 পর্যন্ত নামতা print করো।

number = int(input("Enter a number: "))
for i in range(1, 11):
    print(f"{number } x {i} = {number*i}")

# ! Challenge 4 — Sum of Numbers
# ! 1 থেকে 100 পর্যন্ত সব সংখ্যার যোগফল বের করো।

num = 0
for i in range(1, 101):
    num += i
    print(num)

# ! Challenge 5 — Factorial
# ! User-এর কাছ থেকে একটি সংখ্যা নিয়ে তার factorial বের করো।

num = int(input("Enter a number: "))
fact = 1
for i in range(1, num+1):
    fact *= i
print(fact)

# ! Challenge 6 — Prime Number
# ! একটি সংখ্যা Prime Number কিনা পরীক্ষা করো।

number = int(input("Enter a number: "))

if number <= 1:
    print("It's not prime number")
else:
    for i in range(2, number):
        if number%i == 0:
            print("It's not prime number")
            break # break jate multiple print na hoy
        else:
            print("It's a prime number")

# ! Challenge 7 — FizzBuzz
# ! 1 থেকে 100 পর্যন্ত print করবে।
# ! - 3 দিয়ে বিভাজ্য হলে Fizz
# ! - 5 দিয়ে বিভাজ্য হলে Buzz
# ! - উভয় দিয়ে বিভাজ্য হলে FizzBuzz
# ! - অন্যথায় সংখ্যাটি print করবে।

for i in range(1, 101):
    if i%3 == 0 and i%5 == 0:
        print("FizzBuzz")
    elif i%3 == 0:
        print("Fizz")
    elif i%5 == 0:
        print("Buzz")
    else:
        print(i)