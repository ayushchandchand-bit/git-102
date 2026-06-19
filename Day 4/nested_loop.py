"""
Nested loop - a loop inside loop
"""
#
for row in range(3):
    for col in range(4):
        print(f"({row}{col})")
    print()










colors = ["Red", "Blue"]
sizes = {"S", "M","L"}
print("Generating variants")
for color in colors:
    for size in sizes:
        #sku = f"Tshirt - {color[:3].upper()} - {size}"
        print(f"{color}/ {size}")
 