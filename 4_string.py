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

#If we want to start from right end we can use negative indexing. -1 is the last index
language = 'Python'
Last_letter = language[-1]
print(Last_letter)
second_last = language[-2]
print(second_last)

#Slicing 
language = 'Python'
first_three_letters = language[0:3]   # Starts at 0 index up to 3 but not including 3
last_three_letter = language[3:6]
print(first_three_letters)
print(last_three_letter)

#Skipping charater while splitung pythin strings
language = 'Python'
dtr = language[0:6:2] #At idenx 0 = start, index 6 = stop, index 2 = step (this mean take on character and skip the next one.)
print(dtr)

#Escape sequence
print('I hope everyone is enjoying the python challenge. \nDo you?') # Line breaker
print('Days\tTopics\tExercises') # \t tells python to add a space but a bigger one
print('Day 1\t3\t5')
print('Day 2\t3\t5')
print('Day 3\t3\t5')
print('Day 4\t3\t5')
print('Day 5\t3\t5')
print('\\')  #This is how to write a back slash symbol
print('I love my \"dog\"') #\"dog\" is  you putnstring in inverted commas 

#String Methods
#Capitalize()
challenge ='thirty days python'
print(challenge.capitalize())

#Count(): Returning the reoccurrence of a substring in a string , count(substring, start, end) Checking if sstring ends with a particular ending
challenge = 'thirty days python'
print(challenge.count('y'))
print(challenge.count('y', 7, 14))
print(challenge.count('th'))

