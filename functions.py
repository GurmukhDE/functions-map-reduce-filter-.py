"""Write a Python Program to implement your own myreduce() function which works exactly like Python's built-in function reduce()"""


l = [2,3,5,6,7,8,8,9]
a = l[0]

def myreduce(add,l):
    return a
def add(a,b):
    return a+b
for i in range(1,len(l)):
    b = l[i]
    a = add(a,b)
print(myreduce(add,l))    


#---------------------------------------------


from functools import reduce
def add(a,b):
    return a+b
  reduce(add,l)

#-------------------------
reduce(lambda a,b: a+b, l)

#------------------------------------------------------

"""Write a Python program to implement your own myfilter() function which works exactly like Python's built-in function filter()"""

l = [1,2,3,4,5,6,7,8,11,1,3]
m = []

def myfilter(is_even,l):
    return is_even(a)
def is_even(a):
    for i in l:
        if i%2==0:
            m.append(i)
    print(m)
myfilter(is_even,l)

#----------------------------------------------

list(filter(lambda x : x%2 ==0 , l))

list(filter(even,l))

"""Implement List comprehensions to produce the following lists. Write List comprehensions to produce the following Lists
['x', 'xx', 'xxx', 'xxxx', 'y', 'yy', 'yyy', 'yyyy', 'z', 'zz', 'zzz', 'zzzz']

['x', 'y', 'z', 'xx', 'yy', 'zz', 'xxx', 'yyy', 'zzz', 'xxxx', 'yyyy', 'zzzz']

[[2], [3], [4], [3], [4], [5], [4], [5], [6]] [[2, 3, 4, 5], [3, 4, 5, 6], [4, 5, 6, 7], [5, 6, 7, 8]] [(1, 1), (2, 1), (3, 1), (1, 2), (2, 2), (3, 2), (1, 3), (2, 3), (3, 3)]"""


word_1=list('xyz')
word_2=[x*n for x in word_1 for n in range(1,5) ]
print(word_2)


word_3=[x*n for n in range(1,5) for x in word_1 ]
print(word_3)


number=[2,3,4]
number_1=[[x+n] for x in number for n in range(0,3)]
print(number_1)


number_2=[2,3,4,5]
number_3=[[x+n for n in range(0,4)] for x in number_2 ]
print(number_3)


number_4=[1,2,3]
number_5= [(b,a) for a in number_4 for b in number_4]
print(number_5)









