Python 3.14.1 (tags/v3.14.1:57e0d17, Dec  2 2025, 14:05:07) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#string methods
#len()
a="codegnan"
len(a)
8
b="python course"
len(b)
13
c=""
len(c)
0
d=" "
len(d)
1
#count()
a="twinkle twinkle little star"
a.count("twinkle")
2
a.count("little")
1
a.count("t")
5
a.count("k")
2
a.count("")
28
a.count(" ")
3
a.count("z")
0
#find a string
a="python"
a[1]
'y'
a.find("n")
5
b="codegnan"
b.find("n")
5
#escape sequences
#\n->new line
#\t->tab space
a="name\nmobileno\tmailid\ncity"
print(a)
name
mobileno	mailid
city
b="name:jaswanth\nmobileno:6302824818\tmailid:jaswanthmatta123@gmail.com\ncity:vij"
print(b)
name:jaswanth
mobileno:6302824818	mailid:jaswanthmatta123@gmail.com
city:vij
#replace
a="wait wait until you succeed"
a.replace("wait","work")
'work work until you succeed'
a.replace("wait","work",1)
'work wait until you succeed'
b="wait until you succeed"
b.replace("wait","work")
'work until you succeed'
#upper()
a="hello"
a.upper()
'HELLO'
#lower()
b="HI"
b.lower()
'hi'
c="python"
#capitalize()
c="python"
c.capitalize()
'Python'
d="i am in class"
d.capitalize()
'I am in class'
#title()
a="python"
a.title()
'Python'
b="python course"
b.title()
'Python Course'
c="i am in class"
c.title()
'I Am In Class'
#conditions
a="code"
a.isupper()
False
a.islower()
True
a.startswith("c")
True
a.endswith("e")
True
a.isalpha()
True
b="python course"
b.isalpha()
False
b.isdigit()
False
c="1234"
c.isdigit()
True
c.isalnum()
True
e="jashu@1234"
e.isalnum()
False
f="jashu1234"
f.isalnum()
True
#strip
#lstrip(),rstrip()
a="     jashu     "
a.strip()
'jashu'
a.lstrip()
'jashu     '
a.rstrip()
'     jashu'
#split()
a="python java c c++"
a.split()
['python', 'java', 'c', 'c++']
b="i am learning python course"
b.split()
['i', 'am', 'learning', 'python', 'course']
#join
a="python","java","c","c++"
"".join(a)
'pythonjavacc++'
" ".join(a)
'python java c c++'
"k".join(a)
'pythonkjavakckc++'
#concatenation
a="code"
b="gnan"
print(a+b)
codegnan
a="python"
b="course"
print(a+b)
pythoncourse
print(a+" "+b)
python course
fname="jaswanth"
lname="m"
print(fname+lname)
jaswanthm
print(fname+" "+lname)
jaswanth m
print(fname.title()+" "+lname.title())
Jaswanth M
print((fname+" "+lname).title())
Jaswanth M
#formatting
a=3
b=6
print(a+b)
9
print("the sum is",a+b)
the sum is 9
city="vij"
>>> print("the city is",city)
the city is vij
>>> name="jaswanth"
>>> print("name is",name)
name is jaswanth
>>> #format method
>>> a="motu"
>>> b="patlu"
>>> print("hello {}{}".format(a,b))
hello motupatlu
>>> print("hello {} {}".format(a,b))
hello motu patlu
>>> print("hello {} hello {}".format(a,b))
hello motu hello patlu
>>> #fstring
>>> a="sita"
>>> b="ram"
>>> print(f"hello {a}{b}")
hello sitaram
>>> print(f"hello {a} {b}")
hello sita ram
>>> print(f"hello {a} hello {b}")
hello sita hello ram
