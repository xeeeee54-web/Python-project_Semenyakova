
# Описать функцию Swap(X, Y), меняющую содержимое переменных X и Y.

def swap(x, y):
    temp = x
    x = y
    y = temp
    return x, y


def check(prompt):
    while True:
        try:
            return float(input(prompt).replace(",", "."))
        except ValueError:
            print("Введите числовое значение!")


a = check("Введите A: ")
b = check("Введите B: ")
c = check("Введите C: ")
d = check("Введите D: ")

a, b = swap(a, b)
c, d = swap(c, d)
b, c = swap(b, c)

print(f"A = {a}")
print(f"B = {b}")
print(f"C = {c}")
print(f"D = {d}")