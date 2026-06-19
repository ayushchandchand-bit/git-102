"""
return - SEND CALUE BACK SO THAT IT CAN BE USED
"""
def add(a,b):
    return a+b
total = add(4,5)
print(add(9,10))
print(total)


def safe_divide(a,b):
    if b== 0:
        return "Cannot divide by 0"
    return a/b
totals=safe_divide(2,1)
print(totals)
## Fuction can also return multiple value 
#python put them in a tuples



def min_max_avg(numbers):
    return min(numbers), max(numbers),sum(numbers)/len(numbers)

scores = [65,32,76,90,54]
print(min_max_avg(scores))
low , high , avg = min_max_avg(scores)
print(f"Lowest:{low}, Highest : {high},Avg :{avg}")