import sys
import logging
logging.basicConfig(level=logging.INFO)


def main():
    math = int(input("Podaj działanie, posługując się odpowiednią liczbą: 1 Dodawanie, 2 Odejmowanie, 3 Mnożenie, 4 Dzielenie: "))
    a = float(input("Podaj składnik 1. "))
    b = float(input("Podaj składnik 2. "))
    if math == 1:
        total = a + b
        logging.info(f"Dodaję {a} i {b}")
    elif math == 2:
        total = a - b
        logging.info(f"Odejmuję {a} i {b}")
    elif math == 3:
        total = a * b
        logging.info(f"Mnożę {a} i {b}")
    elif math == 4:
        total = a / b
        logging.info(f"Dzielę {a} i {b}")
    else:
        print("Nie można wykonać działania")
        exit()
    print("Wynik to ", (total))

if __name__ == "__main__":
    main()