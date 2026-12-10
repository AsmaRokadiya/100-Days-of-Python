#My first Python code
print ("Day 1 of Python Journey !")
print('This is Asma Rokadiya.\nI am a computer science engineer\nThank you for visiting my Github\n\n')
print("Welcome"+"!")

#This code will take input from user using input()
# Shortcut to write comment is cmnd + /
print("Thank you "+input("Could you please share your name"))

# Variables
Hobby=input("Could you share your hobby?")
print("Wow " + Hobby + "! That is the great Hobby")

# To count the characters
print(len(Hobby))

# Exercise
username=input("Enter user name")
length=len(username)
print(length)

# switch the content of the variable
glass1= "Milk"
glass2= "Juice"
# Answer
glass3=glass1
glass1=glass2
glass2=glass3

# Final Exersice
# Create a greeting for your program.
# Ask the user for the city that they grew up in and store it in a variable.
# Ask the user for the name of a pet and store it in a variable.
# Combine the name of their city and pet and show them their band name.

print("Let's create your game name")
city=input("Enter your city name\n")
pet=input("Enter your pet name\n")
print("Your game name could be " + city + " " +pet)