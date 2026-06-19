"""
Parameters (name in def) - arguments (value you pass)
"""
def greet(name):
    """Greet one person by name"""
    print(f"Hello {name}")

greet("Ben")
#arguments can be expressions
raw = "   Chetan   "
greet(raw.strip().title())

#Multiple paraments -> matched by postions
def book_ticket(name,seat,price):
    """Print a booking line"""
    print(f"name : {name} -> Seat : {seat} (Rs{price})")

book_ticket("Arjit","38",9000)

order = [101,102,103]

def confirm_order(order_id):
    print(f"Order #(order_id) confirment.out for Delivery")

for oid in order:
    confirm_order(oid)