#Sets,Frozensets and Mapping (Dictionaries)

#Sets -->A Set is a Unique collection of similar or disimilar elements
#We use seet() to create a set..When we start inserting the elements -->{}
#by separating commas.A set is an Unordered collection,Mutable,Unindexed

data = set()
print(data)
print(len(data))
print(type(data))
data = set((1,3,4,5,2,3,4))
print(data)
print(len(data))

subjects = {'python','aptitude','sql'}
print(subjects)
print(type(subjects))

#TypeCasting --> set int,float,bool,str,list,tuple...
#b = int(data)
#print(b)
c = bool(data)
d = str(complex(float(int(bool(set())))))
print(d)
print(type(d))
f = list({1,2,3,4,5})
print(f)
print(len(f))
g = tuple({1,4,5,6,4,5})
print(g)
print(len(g))
h = str({1,3,4,5})
print(h)
print(len(h))

#FrozenSet --> FrozenSets are immutable,Unindex,Umordered,Umique,values
e = frozenset((1,3,4,5,4,5))
print(e)
print(type(e))
print(len(e))
#Typecasting of a Frozenset --> bool,str,set,list,tuple
b = set(g)
print(b)
print(type(b))

#Mapping objects (dictionaries) -->Ordered,Mutable collection,we have
#key-value pairs,keys must be umique and indexed bye keys

user = {'id':'CGVI0299',
        'name':'pavan',
        'batch':'DA-vsp-010',
        'place':'vizag'}
print(user)
print(len(user))
print(user['name'])
print(user['batch'])
#Typecasting for dictionary --> bool,set,list,tuple,str,frozenset...

#Comments --> Single line comments we use -->"#"
#Multi line comments (doc string) --> triple single quotes(''',''')

#Operators --> Operators perform operations over operands
#Arithmetic Operators --> +,-,*,/(float division),// (Floaring Division)
#%(modules),**(exponential)
#Comparision Operators (Relational Operators)
#Assignment Operators
#Logical Operators --> and,or,not
#Identity Operators --> in,not in
#Bitwise Operators -->
price = 44
quantity = 2
print(price*quantity)
print(price/2) #resul is always in float
print(price//2)#result is always in integer
print(price % 2)#result is always remainder
print(price ** 2)
      




































