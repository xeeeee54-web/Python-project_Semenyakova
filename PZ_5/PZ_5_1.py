# Составить функцию, которая напечатает сорок любых символов

def print_symbols(symbol):
    print(symbol * 40)


def check(prompt):
    while True:
        try:
            symbol = input(prompt)
            if len(symbol) != 1:
                raise ValueError
            return symbol
        except ValueError:
            print("Введите только один символ!")


symbol = check("Введите любой символ: ")

print_symbols(symbol)
