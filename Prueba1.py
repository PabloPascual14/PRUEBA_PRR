import random

numero_secreto = random.randint(1, 10)
intentos = 0
adivinaste = False

print("🎯 Adivina el número entre 1 y 10")

while not adivinaste:
    intento = int(input("Escribe tu número: "))
    intentos += 1

    if intento == numero_secreto:
        print("🎉 ¡Correcto! Lo lograste en", intentos, "intentos")
        adivinaste = True
    elif intento < numero_secreto:
        print("🔼 Es un número mayor")
    else:
        print("🔽 Es un número menor")