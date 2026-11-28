
# Вариант 29. Задача 1.
# Найти произведение 1.1 * 1.2 * 1.3 * ... (N сомножителей)

while True:
    try:
        N = int(input("Введите целое число N больше 0: "))


        if N <= 0:
            print("Ошибка! Число должно быть больше 0")
            continue

        # Вычисляем произведение
        S = 1.0
        number = 1.1

        for i in range(N):
            S *= number
            number += 0.1


        print("Произведение равно:", round(S, 10))
        break

    except ValueError:
        print("Ошибка! Введите ЦЕЛОЕ число")
