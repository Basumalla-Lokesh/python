# LITERALS, PUNCTUATORS, OPERATORS


#LITERALS --> these are the constants assigned to a variables
 and literals are fixed constant values written directly inthe code

name = "lokesh"
age = 25
percentage = 77.53
validation = True
print(type(percentage)) #returns the object of an object
print(type(validation))

#PUNCTUATORS --> they help us in storing the data -->[],()'{}
#[] --> Lists, () --> tuples, {} --> dictionaries and sets

#Operators --> Operators are symbols that perform operations on operands
# +, -, *, /, **, % (modules), //
"""
price = 1250
discount = 0.10
tax = 0.05
final_bill=(price-(price*discount))
new_bill=final_bill+final_bill*tax
print(new_bill)
"""
#Datatypes --> Built-in datatypes --> Numeric datatypes, Boolean datatype
#None type,sequences (collections) --> strings,Lists,Tuples,Sets,Dictionaries
#(Mapping)
#python by befault allows type (implicit)

#NUMERIC --> int,float,comples,  #Numeric -->numeric means it related to numbers.
#integer --> fixed quatities 0-9 --> base10
age = 25
print(age)
print(type(age))  
      
#float --> discount,prices,temperature,pressure,humidity... -->float means numbers wih a decimal points is called float.
discount = 0.5
temperature = 33.5
pressure = 1.56
rainfall = 12.5
print(rainfall)
print(type(rainfall))

#complex --> real and imaginary  -->complex means number with a real part and an imaginary party.
example-->3 is real and 4j is imaginary part
i4 = 23
data = 2+4
print(data)
#so "i" is not needed we use "j"
data = 2+4j
print(data)
print(type(data))

#boolean -->validation True/false
valid = True
print(valid)
print(type(valid))

#Typecasting --> converting one datatype to another datatype
#int --> float,complex,bool
#every built-in datatype is a built-in function...
age = 25
b = float(age)
print(b)
print(type(b))
c = float()
print(C)
d = complex(age) #converting to complex type...
print(d)
e = bool(age) #bool(anything) --> True,bool(noting) -->False
print(e)
print(type(e))
   
      
      
     
