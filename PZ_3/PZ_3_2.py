


n = int(input("Введите количество чисел: "))

k = 0
i = 0

while i < n:
    x = float(input("Введите число: "))
    if x == 0:
        k += 1
    i += 1

print("Количество нулей:", k)
