sia = []

for i in range(50):

    sia.append(i * 65)

print(sia)

# tuple-ში შეგვიძლია შევინახოთ სხვადასხვა ტიპის მნიშვნელობები (სტრინგები, რიცხვები, და ა.შ.).
# პითონში ინდექსაცია 0-დან იწყება. კონკრეტული ელემენტის გამოსატანად
# კვადრატულ ფრჩხილებში ვუთითებთ მის ინდექსს.
# უარყოფითი ინდექსები ელემენტებს ბოლოდან (მარჯვნიდან მარცხნივ) ითვლის (-1 ბოლოა).

thistuple = ("apple", "banana", "cherry")
print(thistuple[1])  # გამოიტანს: banana

thistuple = ("apple", "banana", "cherry", "orange")
print(thistuple[-1])  # გამოიტანს: orange
print(thistuple[-2])  # გამოიტანს: cherry