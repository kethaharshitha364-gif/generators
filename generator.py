#generator
#No tuple comprehension in above cases if we remove those braces and keep parenthesis( and the outcome is generator.
#it is written in () braces.it only has sets,tuples,lists.it is also a function
'''a=[i for i in range(16)]
print(a)
print(type(a))'''

'''a=(i for i in range(16))
print(a)
print(*a) #for unpacking we use this * here
print(type(a))'''

'''print(list(a))'''
'''print(tuple(a))'''
'''print(set(a))'''

#GENERATOR:-A generator is also a function which can be used as an iterator(loop) by producing group of values where we use yield keyword
#"YIELD V/S RETURN"
#return will terminate the function where as yield can pass the function and go on with very successive iteration.
#for return we will not use *
'''a,b=[int(x) for x in input ("enter the values").split(",")]
def check(a,b):
    while a<b:
        #yield a
        a=a+1
        yield a
print(*check(a,b))'''

'''a,b=[int(x) for x in input ("enter the values").split(",")]
def check(a,b):
    while a<b:
        a=a+1
        return a
    #return a
print(check(a,b))'''






