Python 3.14.0 (tags/v3.14.0:ebf955d, Oct  7 2025, 10:15:03) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#insert()
a=["apple","banana","mango"]
a.insert(1,"kiwi")
a
['apple', 'kiwi', 'banana', 'mango']
a.insert(2,"kiwi")
a
['apple', 'kiwi', 'kiwi', 'banana', 'mango']
['apple', 'kiwi', 'kiwi', 'banana', 'mango']
['apple', 'kiwi', 'kiwi', 'banana', 'mango']

a=["black","white","red","pink"]
a.index("white")
1
a.copy()
['black', 'white', 'red', 'pink']
b=a.copy
b
<built-in method copy of list object at 0x00000234804AB480>
b=a.copy()
b
['black', 'white', 'red', 'pink']
a=["biryani","samosa","panipuri"]
a.sort()
a
['biryani', 'panipuri', 'samosa']
b=[8,4,5,2,1]
b.sort()

>>> b
[1, 2, 4, 5, 8]
>>> c=[-8,-4,-5,-2,-1]
>>> c.sort()
>>> 
>>> c
[-8, -5, -4, -2, -1]
>>> d=["ml","al","ds"]
>>> d.revers
Traceback (most recent call last):
  File "<pyshell#27>", line 1, in <module>
    d.revers
AttributeError: 'list' object has no attribute 'revers'. Did you mean: 'reverse'?
>>> d.revers()
Traceback (most recent call last):
  File "<pyshell#28>", line 1, in <module>
    d.revers()
AttributeError: 'list' object has no attribute 'revers'. Did you mean: 'reverse'?
>>> d.reverse()
>>> d
['ds', 'al', 'ml']
>>> #pop() means complete to remove
>>> a=["hey","hei","hai"]
>>> a.pop()
'hai'
>>> a
['hey', 'hei']
>>> a.pop(1)
'hei'
a
['hey']
a=["hi","hello"]
a.remove("hello")
a
['hi']

#len()
a="hello"
len(a)
5
b=["hello"]
len(b)
1
#count()
a=["sun","moon","star","sky"]
a.count("moon")
1
KeyboardInterrupt
