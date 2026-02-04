#string for  text
#interger for whole numbers
#float for decimals
#Booleam for True or false

age = 20 #interger
length = 4.5 #float
greeting = "Hello there" #string
hasFeathers = True #Booleam

#Data structures----multiple values stored in one variable
fruits = ["Banana", "Apple", "Mango", "Berry", "cherry"] #list-ordered and changeable
Courses = ["MIT", "cybersecurity"] #Array - similar datatypes
cars = ("Mazda", "Volvo", "BMW", "Ford", "Honda") #Tuple - ordered and unchangeable
countries = {"kenya","Rwanda","Berlin","Melbourne"} #set -unorderd and unchangable
student = {"firstname" : "Ester",
           "Course" : "MIT",
           "age" : 20,
           "nationality" : "Kenyan",
           "Gender" : "female"
           }

print(age)
print("The length is", length)
print(countries)
print(student["nationality"])
print(greeting)
print(hasFeathers)
print(fruits)

#Typecasting --converting one data type to another.
print(float(age))


