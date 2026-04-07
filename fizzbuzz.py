import sys

# Funkcija, lai pārbaudītu, vai ievade ir skaitlis
def get_N():
    if len(sys.argv) < 2:
        print("Lūdzu norādi skaitli N kā argumentu, piem.: python fizzbuzz.py 15")
        exit()
    try:
        return int(sys.argv[1])
    except ValueError:
        print("Nav skaitlis! Ievadi veselskaitli.")
        exit()

# Parametri: dalītāji un vārdi
DIVISORS = {3: "Fizz", 5: "Buzz", 7: "Jazz"}  # Bonuss: dalāms ar 7 → Jazz

N = get_N()

# FizzBuzz cikls
for i in range(1, N + 1):
    output = ""
    # pārbauda katru dalītāju
    for div, word in DIVISORS.items():
        if i % div == 0:
            output += word
    if output == "":
        output = str(i)
    print(output, end=", " if i != N else "\n")