qartuli_sufra = ["ხინკალი", "ხაჭაპური", "მწვადი", "ლობიანი", "საცივი"]
qartuli_saxelebi = ["გიორგი", "ნინო", "ლუკა", "მარიამი", "დავითი"]


def food_by_name(food_list, name_list):
    for name in name_list:
        if name == "ლუკა":
            return True

    return False


shedegi = food_by_name(qartuli_sufra, qartuli_saxelebi)
print(shedegi)