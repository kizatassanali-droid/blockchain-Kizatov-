def control_digit(iin):
    numbers = [int(x) for x in iin]

    s = 0
    for i in range(11):
        s += numbers[i] * (i + 1)
    k = s % 11
    if k < 10:
        return k

    weights = [3,4,5,6,7,8,9,10,11,1,2]
    s = 0
    for i in range(11):
        s += numbers[i] * weights[i]
    k = s % 11
    if k < 10:
        return k
    return -1  


iin = input("Введите первые 11 цифр ИИН: ")
digit = control_digit(iin)
if digit == -1:
    print("Ошибка: ИИН некорректный")
else:
    print("Полный ИИН:", iin + str(digit))
