bill = 0
print("Welcome to Python Pizza Deliveries!")
size = input("What size pizza do you want? S, M or L?")

if size == "S":
    bill = 15
    pepperoni = input("Do you want pepperoni on your pizza? yes or no: ")
    if pepperoni == "yes":
        bill += 2

    extra_cheese = input("Do you want extra cheese? yes or no: ")
    if extra_cheese == "yes":
        bill += 1
elif size == "M":
    bill = 20
    pepperoni = input("Do you want pepperoni on your pizza? yes or no: ")
    if pepperoni == "yes":
        bill += 3

    extra_cheese = input("Do you want extra cheese? yes or no: ")
    if extra_cheese == "yes":
        bill += 1
else:
    bill = 25
    pepperoni = input("Do you want pepperoni on your pizza? yes or no: ")
    if pepperoni == "yes":
        bill += 3

    extra_cheese = input("Do you want extra cheese? yes or no: ")
    if extra_cheese == "yes":
        bill += 1

print(f"Your total bill is ${bill}.")