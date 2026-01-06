'''def add(a,b):
    print(a+b)

add(1,3)
add(9,2)


#parametrized fn with return type
def addition(a,b):
    return a+b

result=addition(5,4)
print(result)'''

#function with multiple return values
'''def calculator(a,b):
    return a+b,a-b,a*b,a/b

result1,result2,result3,result4=calculator(10,2)
print(result1,result2,result3,result4)'''


#variable length functions

'''def findmaximum(*args):
    return max(args) #max is a build in function in python for arithmetic operations

maximum=findmaximum(6)
print("Max value is :",maximum)'''


#Anonymous function
 # a function without a name , keyword  used is lambda

add=lambda x,y:x+y
print(add(10,20))