
# Вариант 29. Задача 2.
# Обмен значениями двух переменных

# Функция для обмена значениями
def Swap(X, Y):
    return Y, X



while True:
    try:
        A = float(input("Введите число A: "))
        break

    except ValueError:
        print("Ошибка! Введите ЧИСЛО")



while True:
    try:
        B = float(input("Введите число B: "))
        break

    except ValueError:
        print("Ошибка! Введите ЧИСЛО")



while True:
    try:
        C = float(input("Введите число C: "))
        break

    except ValueError:
        print("Ошибка! Введите ЧИСЛО")



while True:
    try:
        D = float(input("Введите число D: "))
        break

    except ValueError:
        print("Ошибка! Введите ЧИСЛО")


# Меняем местами A и B
A, B = Swap(A, B)

# Меняем местами C и D
C, D = Swap(C, D)

# Меняем местами B и C
B, C = Swap(B, C)


print("Новые значения переменных:")
print("A =", A)
print("B =", B)
print("C =", C)
print("D =", D)
