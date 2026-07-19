Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> salary=20000
>>> bonus=10000
>>> print(salary+bonus)
30000
>>> print("tota")
tota
>>> c=salary+bonus
>>> print("total salary:",c)
total salary: 30000
>>> marks=70
>>> marks+=10
>>> print(marks)
80
>>> print("total marks:",marks)
total marks: 80
>>> admin=pooja
Traceback (most recent call last):
  File "<pyshell#10>", line 1, in <module>
    admin=pooja
NameError: name 'pooja' is not defined
>>> admin='pooja'
>>> password='1234'
>>> admin='pooja'
>>> password=1234
>>> admin=='pooja' and password=1234
SyntaxError: cannot assign to expression
>>> admin=='pooja' and password==1234
True
>>> students='mounik','harika','vithika'
>>> marks=40,50,60
>>> c=students+marks
>>> if mounika in students:
...     print("true")
... 
...     
Traceback (most recent call last):
  File "<pyshell#22>", line 1, in <module>
    if mounika in students:
NameError: name 'mounika' is not defined
>>> if 'mounik' in students:
...     print("true")
... 
...     
true
