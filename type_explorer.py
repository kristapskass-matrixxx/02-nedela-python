# type_explorer.py

# === 1_Pamata_tipi ===
vards = "Kristaps"
print(vards, "->", type(vards))

pilseta = 'Riga'
print(pilseta, "->", type(pilseta))

vecums = 42
print(vecums, "->", type(vecums))

augums = 1.84
print(augums, "->", type(augums))

ir_nodarbinats = True
print(ir_nodarbinats, "->", type(ir_nodarbinats))

papildus_zina = None
print(papildus_zina, "->", type(papildus_zina))

print("\n=== 2. TRUTHY / FALSY piemēri ===")
# Falsy piemēri
if "":
    print("Šis neizpildās")
else:
    print("Tukša virkne ir FALSY")

if 0:
    print("Šis neizpildās")
else:
    print("0 ir FALSY")

if []:
    print("Šis neizpildās")
else:
    print("Tukšs saraksts ir FALSY")

if None:
    print("Šis neizpildās")
else:
    print("None ir FALSY")

# Truthy piemēri
if [1, 2, 3]:
    print("Saraksts ar vērtībām ir TRUTHY")

if -5:
    print("Negatīvs skaitlis arī ir TRUTHY")

if " ":
    print("Virkne ar atstarpi ir TRUTHY")

if "0":
    print("Virkne '0' ir TRUTHY")

print("\n=== 3. DATU TIPU KONVERSIJAS ===")
# Veiksmīgas konversijas
a = int("123")
print("int('123') ->", a, type(a))

b = int(3.99)  # float uz int (noapaļošana uz leju)
print("int(3.99) ->", b, type(b))

c = float("5.5")  # string uz float
print("float('5.5') ->", c, type(c))

# Robežgadījumi - kļūdas
try:
    int("abc")
except ValueError as e:
    print("int('abc') kļūda ->", e)

try:
    float("hello")
except ValueError as e:
    print("float('hello') kļūda ->", e)

# Virkņu savienošana
print("\n=== 4. VIRKŅU SAVIENOŠANA ===")
print("5" + "3")            # "53"
# print("5" + 3)            # TypeError! komentēts, lai kods netrūktu
print(int("5") + 3)         # 8

# Bool kā int un jauktā aritmētika
print("\n=== 5. BOOL KĀ INT / JAUKTĀ ARITMĒTIKA ===")
print(bool(""))             # False
print(bool("text"))         # True
print(True + True)          # 2
print(True * 10)            # 10
print(False + 5)            # 5