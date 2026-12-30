x = 12
y = 5
z = 2.5

sum_result = x+y
multiply_result = y * z

print("ჯამი არის:", sum_result)
print("ნამრავლი არის", multiply_result)


total_seconds = 4500

minutes = total_seconds // 60
seconds = total_seconds % 60

print(total_seconds, "წამი არის", minutes, "წუთი და", seconds, "წამი")


number = 3

number = number ** 3
number = number - 5

print(number)
print(type(number))

score = 78

if score <50:
    score = 50


item_name = "ყავა"
price = 4.50
quantity = 3

total_cost = price * quantity

if total_cost > 10:
    has_discount = True
else:
    has_discount = False

print("პროდუქტი", item_name)   
print("ფასი", price) 
print("რაოდენობა", quantity)
print("სრული ღირებულება", total_cost)
print("ფასდაკლება", has_discount)

print("    " + "*")
print("  " + "*" * 5)
print( "*" * 9)

print(" " + " *" * 2)
print("*'HELLO'*")