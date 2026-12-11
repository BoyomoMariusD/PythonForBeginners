#Variables in python


first_name = "Boyomo"
last_name = "marius"
country = "Cameroon"
city = "Bamenda"
age = 23
is_married = False

skills = ["HTML", "CSS", "JS", "REACT", "PYTHON", "DESIGN"]

personal_info = {
    "firstname" : "boyomo",
    "Lastname" : "marius",
    "country" : "cameroon",
    "city" : "bamenda"
}

#PRINTINGS THE VAKUES STORED ABOVE

print("<<<<<<<<<<<<<===>>>>>>>>>>>>>")
print("First Name:" , first_name)
print("First Name lenght:" , len(first_name))
print("<<<<<<<<<<<<<===>>>>>>>>>>>>>")
print("Last Name:" , last_name)
print("Last Name lenght:" , len(last_name))
print("<<<<<<<<<<<<<===>>>>>>>>>>>>>")
print("country:", country)
print("City:", city)
print("Age:", age)
print("<<<<<<<<<<<<<===>>>>>>>>>>>>>")
print("Married:", is_married)
print("<<<<<<<<<<<<<===>>>>>>>>>>>>>")
print("Skills:", skills)
print("<<<<<<<<<<<<<===>>>>>>>>>>>>>")
print("Personal Information:", personal_info)

#DECLARING MULTIPLE VARIABLES IN PNE LINE

first_name, last_name, country, age, is_married = "BOYOMO", "MARIUS", "CAMEROON", 26, True

print(first_name,   last_name,   country,   age,   is_married)
