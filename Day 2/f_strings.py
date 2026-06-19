"""
f - string :
"""

name = "ayush"
age=20
location = "lucknow"

print(" You are " + str(age) + " year old " )
print(f"You are {age} years old ")
print(f"Next year you will be {age +1} years old")

#Formatting Numbers with f string

price = 2499.5
print(f"Price : Rs {price:.2f}")
print(f"Price is:{1000000:,}")
print(f"Price is : Rs {price:,.2f}")