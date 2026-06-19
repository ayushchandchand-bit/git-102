"""
String Methods - Built in tools for cleaning and transforming
"""
text = "ayush chand"
print(text.upper())
print(text.lower())
print(text.title())
print(text.capitalize())
# print(text)



messy = "   hello world   "
print(f"[{messy.strip()}]")

messy = "   hello world   "
print(f"[messy.strip()]")

messy = "    hello world   "
print(messy)


print(messy.strip().upper())
print(messy.strip().capitalize())
print(messy.strip().title())