'''
Numeric datatypes -->int,float,complex
boolean --> True/False
'''
#boolean --> validation and checking cases
password = True
print(type(password))

#convert the above case --> other types --> in,float,complex
a = int(password)
print(a)
print(type(a))
b = float(password)
c = complex(password)
print(b,c)
d = bool(password)
print(d)

#int,float,complex can perform arithematic operations
print(2 + 4.5 + True + 35 + 2 + 5j)

print(True * 45)
print(False * 0 + 35)
#follow BODMAS --> brsckets,division,multiplication,addition,subtraction

#SEQUENCE TYPES --> Lists,Strings,Tuples,Sets,FrozenSets,Mapping (Dict)

#sequence is a collection 0f objects (same/different)

#Lists --> A list is a mutable,ordered,indexed,heterogenous sequence type
#we will enclose it in square brackets,we sep by commas

subjects = []
print(subjects)
print(type(subjects))
print(len(subjects)) 
#len() which returns the no.of items in a collection

subjects = ['python',1.5,'mysql',1.5,'aptitude']
'''  
print(subjects)
print(type(subjects))
print(len(subjects))
#index starts at '0' and ends at len(obj)-1

#mutable --> we can modify the elements in the collection
subjects[0] = "HTML"
print(subjects)
'''
#Typecasting for above lists --> int,float,complex,bool
'''
a = int(subjects)
print(a)
b = float(subjects)
print(b)
c = complex(subjects)
print(c)
d = bool(subjects)
print(d)
e = bool([])
print(e)
'''

#Strings --> Sequence of Unicode charecters, where we use single,double
name = 'codegnan'
place = 'vizag'
print(name)
print(type(name))
print(len(name))
print(name[2])
'''
#print(int(name)) --> error
#print(float(name)) --> error
print(bool(name))
print(int('1234')) #conversion of numeric string
c = '12.45
d = float(c)
print(d)
print(type(d))
e = [1,2,4]
f = str(e)
print(f)
print(len(f)) #every charecter is mapping into index
'''

#Tuples -->it is an indexed,ordered,immutable sequence,we use parenthesis
#to denote the data.
data = [1,2.5,'codegnan']
print(data)
print(type(data))
print(len(data))
print(data[1])
#data[1] --> 'saketh' #it raises typeError

#convert to int,float,bool,str,list
print(list(data))
print(bool(data))
print(str(data))
#print(float(data))
#print(int(data))





































































































































































































































      





      
