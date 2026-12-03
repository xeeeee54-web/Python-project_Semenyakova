
# Дано целое число N (>0).
# Найти произведение 1.1 * 1.2 * 1.3 * ... (N сомножителей).

while True:
    try:
        N = int(input("Введите число N: "))
        assert N > 0
        break
    except ValueError:
        print("Ошибка! Введите целое число.")
    except AssertionError:
        print("Ошибка! N должно быть больше нуля.")

P = 1
x = 1.1
i = 0

while i < N:
    P *= x
    x += 0.1
    i += 1

print("Произведение:", P)