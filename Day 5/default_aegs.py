"""
Default values
"""

def greet(name,greeting = "Hi"):
    print(f"{greeting}, {name}")

greet("Ayush")
greet("Ayush","Welcome")

#Keyword arguments
def book_tickets(name,seat,price):
    print(f"{name} --> seat {seat} (Rs {price})")

book_tickets("Ayush", "3b",8999)
book_tickets(name="AYUSH",seat="2b" , price=8999,)
book_tickets("Chetan", price=2323,seat="4F")
#  in dono tariko se kar sakte hai
