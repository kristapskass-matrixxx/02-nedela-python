import random

print("Sveiks! Laipni lūdzam minēšanas spēlē!")

while True:  # Ārējais cikls, lai spēlētu vairākas reizes
    pareizais_skaitlis = random.randint(1, 100)
    max_mēģinājumi = 10
    mēģinājumi = 0

    while True:  # Spēles cikls
        ievade = input("Tavs minējums (1-100): ")

        # Pārbauda, vai ievade ir skaitlis
        try:
            minejums = int(ievade)
        except ValueError:
            print("Lūdzu ievadi veselskaitli!")
            continue  # atgriežamies ciklā, ja nepareiza ievade

        mēģinājumi += 1

        if minejums < pareizais_skaitlis:
            print("Par mazu!")
        elif minejums > pareizais_skaitlis:
            print("Par lielu!")
        else:
            print(f"Apsveicu! Uzminēji {pareizais_skaitlis} skaitli {mēģinājumi} mēģinājumos!")
            break  # uzminēja → beidzas iekšējais cikls

        if mēģinājumi >= max_mēģinājumi:
            print(f"Beigas! Pareizais skaitlis bija {pareizais_skaitlis}.")
            break

    # Piedāvā spēlēt vēlreiz
    atbilde = input("Vai spēlējam vēlreiz? (j/n): ").lower()
    if atbilde != "j":
        print("Paldies par spēli! Uz redzēšanos!")
        break