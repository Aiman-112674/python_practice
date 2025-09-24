print("Hello Wrold")
print("Aiman")

print(2*3+5-9)  #6+5=11-9=2
print(4.1667)

print("i am learning coding")

print("i am aiman")

print("4.98*3.987")
print("hellow")

a=2*5+7-9
a 
print(a)
a=a+5
print(a)
a=a-9
print(a)
print("pretty little baby i am so in love with you")
print("I am a programmmer bhur omg")

# #OPERATORS

print(2+1)
print(3-1)
print(3*2) 
print(6/3) #after divide you will get a float num
print(6//3) #after divide you will get int num
print(18%2) #remainder
print(2**3) #power exponent 2x2x2

# #PEMDAS rule --python follows this rule--parenthesis exponent multiple division addition subtraction 
print(3**2/2*3/3+6-4/(2*6)) 

# #STRINGS

print("Hello World") 
print('I am learning python with Dr Aammar on Codanics')
print("I am 'learning' with Dr Aammar")
print('''
      I am aiman .
      my fav thing is to do shopping 
      i am my fav.''')
print("What's up?")
# `` Back ticks
# for writing markdown file 

print('2+3')
#what is typecasting --assignment 
#boolean data 
True
False
#COMMENTS 
#assignment --10 different study cases to use commnets in python 
#VARIABLES---objects containing specific values

x=5
print(x)

y="We are learning python "
print(y)

x=15
print(x)  
#type/class of variables 
type(x)
print(type(x))
print(type(y))
#rules of Variable 
#1--letter name underscore
#2--no num start
#3--spaces are not allowed
#4-- keyword no use
#5--short+descriptive 
#6--- case senstivity (lowercase , uppercase)

# fruits_basket = "mangoes" , "oranges"
# del fruits_basket  #dell fruit basket so nothing print
# print(fruits_basket)
# print(type(fruits_basket))

# #Input Variables

# fruit_basket="Managoes"
# print(fruit_basket)

# #input function
# fruit_basket=input("Which is your fav fruit?")
# print(fruit_basket)

# #input function of 2nd stage 
name = input("what is your name? ")
greetings = "Hello!"

print(greetings, name)
print("Hello!" , name)

#3rd stage input function 
name= input("what is your name? ")
age=input("what is your age? ")
greetings= "Hello!"
print(greetings,name," , You are still young")

#CONDITIONAL LOGICS OPERATOR

# equal to ==
# less then <
# greater then >
# less then and equal to <=
# greater then or equal to <=
# logical operators are either "true","false" , or "yes" , "no" , or "0 , 1"

# is  4 equal to 4?

print(4==4)
print(4!=4)
print(4>3)
print(3>5)
print(5>=2)

# applications of logical operator 

hammad_age = 4
age_at_school = 5
print(hammad_age==age_at_school)

# input+conditionaal logical 
age_at_school = 5
hammad_age=input("How old are you? ")
# hammad_age=int(hammad_age)  #typecasting
print(type(hammad_age))
print(hammad_age==age_at_school)

#DATA TYPE CONVERSION ---TYPE CASTING 

x=10
y=10.2
z="Hello"

print(type(x)) #int
print(type(y))  #float
print(type(z))   #string
#IMPLICIT TYPE CONVERSION 
x = x*y
print(type(x))  #float data type always if int*float = float 
print(x, type(x))

#EXPLICIT TYPE CONVERSION

age = input("What is your age? ")
# #two ways to convert age into int from str
age=int(age)
print( age , type(int(age))) #right now the type of age is str 
print(age , type(float(age)))
age=int(age)

name=input("what is your name ? ")
print(name , type(int(name)))

#IF < ELSE <ELIF

required_age_at_School = 5
hammad_age = 1
# #question -- can hammad go to school?

#if statement

if hammad_age == required_age_at_School:
    print("Hammad can join the school")
    
elif hammad_age > required_age_at_School:
    print("Hammad should join the higher secondary school")
elif hammad_age <=  2:
    print("You should take care of hammad , He is still a baby ")

else :
    print("Hammad can not go to school")

# # FUNCTIONS IN PYTHON 
print("How old are you ? ")
print("we are learning with aammar")
print("we are learning with aammar")
print("we are learning with aammar")

# # how to define function ?
# #1st way
def print_condanics():

    print("we are learning with aammar")
    print("we are learning with aammar")
    print("we are learning with aammar")

print_condanics()

# #2nd way
def print_condanics():

    text = "I am learning with aammar"
    print(text)
    print(text)
    print(text)
print_condanics()

# #3rd way

def print_codanics(text):
    print(text)
    print(text)
    print(text)
print_codanics("I am learning python with Dr Aammar")

# #Defining a function with If , Elif , Else statements

def school_calculator(age):
    if age==5:
        print("Hammad can join the school")
    elif age>5:
        print("Hammad should go to higher school")
    else :
        print("Hammad is still a baby")
school_calculator(2)


# #Defining a function of Future ---ML model of age predications
def future_age(age):
    new_age=age+20
    return new_age
    print(new_age)

future_predicated_age=future_age(21)
print(future_predicated_age)

# #LOOPS 
# #While loops , For Loops

# #while loop 
x=0
while x<5 :
    print(x)
    x=x+1

# #For Loop

for x in range(5,10):
    print(x)

# #array
days = ["Mon","Tue","Wed","Thu","Fri","Sat","Sun"]
for d in days:
    # if (d=="Fri"):break  #loop stops
    # if(d=="Fri"): continue #skips fri
    print(d)


#Import Libraries
# #if you want to print the value of pi -- then we import the library

import math
print("The value of pi is " , math.pi)

import statistics
x=[150,250,350,450]
print(statistics.mean(x))

#numpy , pandas ,matplotlib --imp libraries


#TROUBLESHOOTING 
#1st type error
print("we are learning python with aammar") #no quotation marks or commma ---syntax error
#2nd type error
# print(25/0)    #Zero diivion error , RUN time error
#3rd type error
name = "Aammar"
# print("Hello name")  #semantic error --- dont know what to place 
print("hello " , name)
print("hello" + name)   # for no spacing


#Practice---VARIABLES
samosa = ('Aalo' , 'Piaz' , 'Sabz mirch','Dhania','keema','anardana','maida')

#Pros ---benefits
#1 --- it redues the human effort for coding 
#2---- easy to write the  for long datasets 
#3-- easy to call 
#staretgy-- techniequs for naming variable
#1--- only  those name for variable use jo python ki apni zuban main nae hain 
#--- dont use keywords as variable names
#2---dont ever write variable names with space instead sue underscore_
#3--- no captilize
#4---short and descriptive name for variable ---max 2 word
#5---dont start with special character @ ,$ ,# 
#6--- dont use numbers in start 
#7---meaningful variable name 
#8--- global trends (df-dataframe)
#9--- dont repeat the same variable name
#10--do not use operators in varible name 



