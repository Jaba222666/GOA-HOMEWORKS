width = float (input("Enter width:"))
height = float (input("enter height:"))

are = width * height

print(are)

number = int(input("Enter number: "))

if number % 2 == 0:
    print("your number is even")
else:
    print("your number is odd")


age = int(input("enter your age: "))

if age >=18:
    print("შეგიძლია შეხვიდე")
else:
    print("შესვლა არ შეიძლება")


temperature = int(input("Enter temperature: "))

if temperature <0:
    print("ძალიან ცივა")
elif temperature <= 20:
    print("გრილა")
else:
    print("ძალიან ცხელა")


balance = 500

withdraw_amount = int(input("Enter amount"))

if withdraw_amount <= balance:
    balance = balance - withdraw_amount
    print(balance)
else:
    print("არასაკმარისი თანხა")