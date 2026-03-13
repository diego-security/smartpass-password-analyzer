print("=== ANALIZADOR DE CONTRASEÑAS ===")

password = input("Introduce la contraseña a analizar: ")

longitud = len(password)

mayus = 0
minus = 0
numeros = 0
simbolos = 0

paso = 1
patron = ""

for c in password:

    if c.isdigit():
        tipo = "Número"
        numeros += 1
        patron += "N"

    elif c.isupper():
        tipo = "Mayúscula"
        mayus += 1
        patron += "M"

    elif c.islower():
        tipo = "Minúscula"
        minus += 1
        patron += "m"

    else:
        tipo = "Símbolo"
        simbolos += 1
        patron += "S"

    print("Paso", paso, "→", c, "→", tipo)
    paso += 1


print("\n--- RESULTADO ---")
print("Longitud:", longitud)
print("Mayúsculas:", mayus)
print("Minúsculas:", minus)
print("Números:", numeros)
print("Símbolos:", simbolos)

print("\nPatrón detectado:", patron)


print("\n--- NIVEL DE SEGURIDAD ---")

if longitud < 6:
    print("Nivel: MUY DÉBIL")

elif longitud < 10:
    print("Nivel: MEDIA")

else:
    print("Nivel: FUERTE")


print("\nHerramienta desarrollada por Diego")

print("\n--- ESTIMACION DE ATAQUE ---")

caracteres_posibles = 0

if mayus > 0:
    caracteres_posibles += 26
if minus > 0:
    caracteres_posibles += 26
if numeros > 0:
    caracteres_posibles += 10
if simbolos > 0:
    caracteres_posibles += 33

combinaciones = caracteres_posibles ** longitud

print("Caracteres posibles:", caracteres_posibles)
print("Combinaciones posibles:", combinaciones)

intentos_por_segundo = 1000000000

segundos = combinaciones / intentos_por_segundo
anios = segundos / 60 / 60 / 24 / 365

print("Tiempo estimado para romperla:", anios, "años")

