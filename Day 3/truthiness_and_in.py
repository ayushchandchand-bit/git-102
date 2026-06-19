#falsy values
print(bool(0))
print(bool(0.0))
print(bool(""))
print(bool(None))
print(bool([]))
print(bool({}))


#True values
print(bool(1))
print(bool(-5))
print(bool("hi"))
print(bool("0"))
print(bool(" "))


name= input("Enter your name (or just press ENTER)")
if name:
    print(f"Hello {name}!")
else:
    print("you didnt enter nae")

    # in 
    print("a"in "cat")
    print("a" not in "cat")