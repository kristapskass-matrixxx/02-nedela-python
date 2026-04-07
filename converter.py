# converter.py

# === KONSTANTES ===
KM_TO_MI = 0.621371
MI_TO_KM = 1 / KM_TO_MI

KG_TO_LB = 2.20462
LB_TO_KG = 1 / KG_TO_LB

L_TO_GAL = 0.264172
GAL_TO_L = 1 / L_TO_GAL

USD_TO_EUR = 0.84235020
EUR_TO_USD = 1 / USD_TO_EUR

# === LIETOTĀJA IZVĒLE ===
print("Izvēlies konversiju:") 
print("1) km <-> mi")
print("2) kg <-> lb")
print("3) L <-> gal")
print("4) $ <-> €")

konv_choice = input("> ")

# Funkcija pārbaudei, vai ievade ir skaitlis
def is_number(s):
    try:
        float(s)
        return True
    except ValueError:
        return False

# === KM <-> MI ===
if konv_choice == "1":
    print("Virziens: 1) km -> mi  2) mi -> km")
    direction = input("> ")
    value = input("Ievadi vērtību: ")
    if not is_number(value):
        print("Kļūda: ievadīta nav skaitļa vērtība")
    else:
        value = float(value)
        if direction == "1":
            result = value * KM_TO_MI
            print(f"{value:.2f} km = {result:.2f} mi")
        elif direction == "2":
            result = value * MI_TO_KM
            print(f"{value:.2f} mi = {result:.2f} km")
        else:
            print("Nepareizs virziena izvēles numurs")

# === KG <-> LB ===
elif konv_choice == "2":
    print("Virziens: 1) kg -> lb  2) lb -> kg")
    direction = input("> ")
    value = input("Ievadi vērtību: ")
    if not is_number(value):
        print("Kļūda: ievadīta nav skaitļa vērtība")
    else:
        value = float(value)
        if direction == "1":
            result = value * KG_TO_LB
            print(f"{value:.2f} kg = {result:.2f} lb")
        elif direction == "2":
            result = value * LB_TO_KG
            print(f"{value:.2f} lb = {result:.2f} kg")
        else:
            print("Nepareizs virziena izvēles numurs")

# === L <-> GAL ===
elif konv_choice == "3":
    print("Virziens: 1) L -> gal  2) gal -> L")
    direction = input("> ")
    value = input("Ievadi vērtību: ")
    if not is_number(value):
        print("Kļūda: ievadīta nav skaitļa vērtība")
    else:
        value = float(value)
        if direction == "1":
            result = value * L_TO_GAL
            print(f"{value:.2f} L = {result:.2f} gal")
        elif direction == "2":
            result = value * GAL_TO_L
            print(f"{value:.2f} gal = {result:.2f} L")
        else:
            print("Nepareizs virziena izvēles numurs")

# === USD <-> EUR ===
elif konv_choice == "4":
    print("Virziens: 1) $ -> €  2) € -> $")
    direction = input("> ")
    value = input("Ievadi vērtību: ")
    if not is_number(value):
        print("Kļūda: ievadīta nav skaitļa vērtība")
    else:
        value = float(value)
        if direction == "1":
            result = value * USD_TO_EUR
            print(f"{value:.2f} $ = {result:.2f} €")
        elif direction == "2":
            result = value * EUR_TO_USD
            print(f"{value:.2f} € = {result:.2f} $")
        else:
            print("Nepareizs virziena izvēles numurs")

else:
    print("Nepareiza konversijas izvēle")