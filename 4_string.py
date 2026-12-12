#Single line comment
letter = 'P'
print(letter)
print(len(letter))

greeting = 'Hello, world!'
print(greeting)

sentence = 'i hope you are having a very good time here with us.'

#Multiline string
multiline_string = '''I am a teacher and enjoy teaching.
I did not find any thing as rewarding as empowering people.
this is why i created 30 days fir python.'''
print(multiline_string)

#String Concatination
first_name = "Boyomo"
last_name = "Marius"
space = ' '
full_name = first_name + space + last_name
print(full_name)
print(len(full_name))
print(len(first_name) > len(last_name)) 

#unpacking characters 
language = 'Python'
a, b, c, d, e, f, = language #sequence charater into variable
print(a) #P
print(b) #y
print(c) #t
print(d) #h
print(e) #o
print(f) #n

#Accessing charactes in string by index
language = 'Python'
first_letter = language[0]
print(first_letter)
second_letter = language[1]
print(second_letter)
last_index = len(language) - 1
last_letter = language[last_index]
print(last_letter)