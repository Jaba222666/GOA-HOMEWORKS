age = int(input("18: "))

if age >= 18:
    print("მოგესალმებით, თქვენ სრულწლოვანი ხართ!")
else:
    print("შესვლა შეზღუდულია!")

    temperature = int(input("0: "))

if temperature < 0:
    print("გარეთ ყინავს, ჩაიცვი თბილად!")
if temperature <= 20:
    print("გარეთ ნორმალური ამინდია")
else:
    print("ძალიან ცხელა!")

    balance = 500

withdraw_amount = int(input("350 "))

if withdraw_amount <= balance:
    balance = balance - withdraw_amount
    print("დარჩენილი ბალანსი არის:", balance)
else:
    print("არასაკმარისი თანხა ანგარიშზე!")

    correct_password = "python123"

user_password = input("python222: ")

if user_password == correct_password:
    print("პაროლი სწორია!")
else:
    print("არასწორი პაროლი!")