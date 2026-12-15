## new commit

'''
multiple line comments
'''
'''
name="sumit"
Name="sharma"

print(name)
print(Name)

age=32

if age>30:
    print("age is greater than 30")
print(age)


total=10+20\
+30

print(total)

x=5;y=10;z=x+y
print(z)
'''

'''
num1= float(input("type number 1 : "))
num2= float(input("type number 2: "))

sum= num1+num2
difference= num1-num2
product= num1*num2

print("sum of two numbers is: ",sum)
print("difference of two numbers is: ",difference)
print("product of two numbers is: ",product)
'''

'''
str="sumit"
str=str+" sharma"

print(str)

'''
'''
age = 92
if age > 91 and age < 100:
    print("age is greater than 80")
else:
    print("age is less than 80")
'''

'''
#loops
for i in [1,2,3,4,5]:
print(i)
'''
'''
counter = 0

while counter < 6:
    if counter == 3:
        counter += 1
        continue
    print(counter)
    counter += 1
'''

'''
## list
fruits=["apple","banana","cherry","kiwi","mango","orange","grapes","watermelon"]
print(fruits[0:2])
fruits[0:]="kiwi",
print(fruits)   
'''
'''
numbers=[1,2,3,4,5,6,7,8,9]

print(numbers[0:5])
print(numbers[0:9:2])
print(numbers[::2])
print(numbers[::-1])
'''

'''
## tupple
tupple = 1,"sumit",3.4,4,5,6

first,*second,last=tupple
print(first)
print(second)
print(last)

tupple[0]=100
print(tupple)

student={"name":"sumit","age":32,"city":"delhi"}
studentCopy=student.copy()
student["name"]="sharma"
print(student)
print(studentCopy)

for keys in student.keys():
    print(keys)
'''

'''
## functions
def my_function(num):
    if num%2==0:
        print("number is even")
    else:
        print("number is odd") 
    
my_function(10)

def print_numbers(*args):
        print(type(args))
        print(args)

print_numbers(1,2,3,4,5,6,7,8,9)

'''

'''
## lambda function
lambda_function = lambda x: x*2
print(lambda_function(5))
'''

'''
## comperhensive list
def table(n):
    list1=[1,2,3,4,5,6,7,8,9,10]
    list2=[x*n for x in list1 if x%2==0]
    return list2

print(table(9))
'''
'''
##map funtion
numbers=[1,2,3,4,5,6,7,8,9,10]
def tablefn(x):
    table=list(map(lambda n : n*x,numbers))
    return table

print(tablefn(9))

number1=[1,2,3,4]
number2=[5,6,7,8]

added_numbers=list(map(lambda x,y:x+y,number1,number2))
print(added_numbers)
'''

'''
##Filter function
numbers=[1,2,3,4,5,6,7,8,9,10]
even_numbers=list(filter( lambda x: x%2==0 and x>5,numbers))
print(even_numbers)
'''

'''
## importing modules
from package.maths import add_numbers

print(add_numbers(10,20))
'''

'''
## external library
import csv

with open('data.csv', mode='w', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(['Name', 'Age', 'City'])
    writer.writerow(['Alice', 30, 'New York'])
    writer.writerow(['Bob', 25, 'Los Angeles'])
    writer.writerow(['Charlie', 35, 'Chicago'])

with open('data.csv', mode='r') as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)
'''
