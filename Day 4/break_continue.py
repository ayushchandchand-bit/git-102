"""
Break - Quit the loop
Continue - Skip the round
"""
orders = [100,299,499,1299,80]
for amount in orders:
    if amount > 1000:
        print(f"We have a BIG order :Rs {amount} - stopping")
        break
    print(f"Checked Rs {amount}: Small Order")
     





transactions = [300,343,800,343,-300,-199,400]
income = 0
for t in transactions:
        if t<0:
            print(f"Skipping refund:{t}")
            continue
        income +=t
print(f"Total Income : {income}")


#user se input lena hai or 3 baar password agar galat dala toh system lock ka message

Correct_pin= 1234
attempt_left=3

while attempt_left>0:
     entered_pin = int(input(f"Enter pin . {attempt_left} attempts"))
     if entered_pin == Correct_pin:
          print("Access Granted!!")
          break
     attempt_left -= 1
     print("Wrong pin")
else:
     print("CARD BLOCKED!!")