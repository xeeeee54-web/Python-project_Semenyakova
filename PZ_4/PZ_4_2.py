
# Даны положительные числа A, B, C.
# На прямоугольнике размера A * B размещено максимально возможное
# количество квадратов со стороной C (без наложений).
# Найти количество квадратов.
# Операции умножения и деления не использовать.

while True:
    try:
        A = float(input("Введите число A: "))
        B = float(input("Введите число B: "))
        C = float(input("Введите число C: "))
        assert A > 0 and B > 0 and C > 0
        break
    except ValueError:
        print("Ошибка! Введите корректные числа.")
    except AssertionError:
        print("Ошибка! Все числа должны быть положительными.")

count_A = 0
length_A = A

while length_A >= C:
    length_A -= C
    count_A += 1

count_B = 0
length_B = B

while length_B >= C:
    length_B -= C
    count_B += 1

count = 0
i = 0

while i < count_A:
    count += count_B
    i += 1

print("Количество квадратов:", count)