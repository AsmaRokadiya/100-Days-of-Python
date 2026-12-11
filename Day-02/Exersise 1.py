# Subscripting
# Strings
print("Python Learning"[-1])

# Integer
print(123+456)

#Large integer number i.e., 1,002,234
print(1_002_234)

# Float
print(1.2345)

# Boolean
print(True)
print(False)

# To check data type
print(type("Checking data type"))
print(type(1234))
print(type(1.234))
print(type(True))

# Type conversion or type casting
print(int("345") +int("345"))

# print("Number of letters in your name" + len(input("Your name"))) <--To fix this as it is len is integer value

Name_of_user = input("Your name")
Length_of_name = len(Name_of_user)
print(type(Name_of_user))
print(type(Length_of_name))

print("Number of letters in your name" +str(Length_of_name))

# Mathematics equations
print(123+456)
print(456-123)
print(123*4)
print(456/3)
print(123//3)
print(2**3) #two power 3 calc

# PEMDASLR
# ()
# **
# *
# /
# +
# -
print(3*3+3/3-3)

# Make it to 3
print(3+3-3*3/3)

print(3*(3+3)/3-3)

# The Body Mass Index(BMI) calculation
Height=(float(input("Enter your Height "))*0.3048) #This 0.3048 is to convert feet to meter
Weight=float(input("Enter your Weight "))
BMI=Weight/Height**2
print(round(BMI)) #round function use to round up the decimal numbers
print(round(BMI,2))

# To manipulate number
Num=1
print(Num-+1)

#f-string
# Everything will be written under quotes after f

print(f"Your Height is = {Height}, Your weight is = {Weight}")