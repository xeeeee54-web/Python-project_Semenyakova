
# Дан символ C и строки S, S0.
# После каждого вхождения символа C в строку S
# вставить строку S0.

# ввод символа C с проверкой
while True:
    try:
        c = input('Введите символ C: ')
        assert len(c) == 1
        break
    except AssertionError:
        print('Ошибка, введите ровно один символ!')

# ввод строки S с проверкой
while True:
    try:
        s = input('Введите строку S: ')
        assert s.strip()
        break
    except AssertionError:
        print('Ошибка, строка не должна быть пустой!')

# ввод строки S0
s0 = input('Введите строку S0: ')

print('Исходная строка:', s)

# формирование результирующей строки
result = ''
for symbol in s:
    result += symbol
    if symbol == c:
        result += s0

print('Результирующая строка:', result)
