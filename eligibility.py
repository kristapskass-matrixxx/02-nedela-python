# Ievads lietotājam
vecums_input = input("Ievadi vecumu: ")

# Pārbaude, vai vecums ir skaitlis
try:
    vecums = int(vecums_input)
    if vecums < 0:
        print("Vecums nevar būt negatīvs!")
        exit()
except ValueError:
    print("Lūdzu ievadi skaitli!")
    exit()

# Jā/Nē jautājumi -> pārvēršam uz bool
def yes_no_to_bool(jatpras):
    return jatpras.lower() == "j"

ir_aplieciba = yes_no_to_bool(input("Vai ir autovadītāja apliecība? (j/n): "))
ir_students = yes_no_to_bool(input("Vai ir students? (j/n): "))
ir_veterans = yes_no_to_bool(input("Vai ir veterāns? (j/n): "))

# Nosacījumi
balsošana = vecums >= 18
auto_ire = vecums >= 21 and ir_aplieciba
senioru_atlaide = vecums >= 65 or ir_veterans
studentu_atlaide = 16 <= vecums <= 26 and ir_students

# Rezultātu izvadīšana
print("\n---")
print(f"Balsošana:        {'Jā ✓' if balsošana else 'Nē ✗'}")
print(f"Auto īre:         {'Jā ✓' if auto_ire else 'Nē ✗'}")
print(f"Senioru atlaide:  {'Jā ✓' if senioru_atlaide else 'Nē ✗'}")
print(f"Studentu atlaide: {'Jā ✓' if studentu_atlaide else 'Nē ✗'}")