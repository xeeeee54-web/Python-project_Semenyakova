
# Вариант 29. Задача 2.
# Найти количество квадратов на прямоугольнике

while True:
    try:
        A = float(input("Введите положительное число A: "))

        if A <= 0:
            print("Ошибка! Число должно быть больше 0")
            continue

        break

    except ValueError:
        print("Ошибка! Введите ЧИСЛО")


while True:
    try:
        B = float(input("Введите положительное число B: "))

        if B <= 0:
            print("Ошибка! Число должно быть больше 0")
            continue

        break

    except ValueError:
        print("Ошибка! Введите ЧИСЛО")


while True:
    try:
        C = float(input("Введите положительное число C: "))

        if C <= 0:
            print("Ошибка! Число должно быть больше 0")
            continue

        break

    except ValueError:
        print("Ошибка! Введите ЧИСЛО")


# Находим количество квадратов вдоль стороны A
count_a = 0
remaining_a = A

while remaining_a >= C:
    remaining_a -= C
    count_a += 1


# Находим количество квадратов вдоль стороны B
count_b = 0
remaining_b = B

while remaining_b >= C:
    remaining_b -= C
    count_b += 1


# Считаем общее количество квадратов
# Используем циклы вместо умножения
total = 0

for i in range(count_a):
    for j in range(count_b):
        total += 1


# Выводим результат
print("Количество квадратов:", total)
