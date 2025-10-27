age=int(input("give mr ur age:"))
day=input("give me day:")

price=12 if age>=18 else 8

if day=="Wednesday":
    price=price-2
    
print("Ticket price for u is $",price)    