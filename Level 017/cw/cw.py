my_own_list = [
    "LOMI",
    "vashli",
    "msxali",
    "atami",
    15,
    True,
    22.2
]

list1 = my_own_list[0:5]
list2 = my_own_list[3:7:2]

print(list1)
print(list2)






my_own_list = [
    "LOMI",  # 0
    "vashli",  # 1
    "msxali",  # 2
    "atami",  # 3
    15,  # 4
    True,  # 5
    22.2,  # 6
]
for i in range(2001):
    my_own_list.append(i)
print(my_own_list)



def lion():
    empty_list = []
    for i in range(5000):
        empty_list.append(i)
    print(empty_list)
lion()