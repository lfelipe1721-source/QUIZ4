import random
from datetime import datetime


def generar_nombre():
    nombres = ["Link", "Felipe", "Andres", "Julian", "Juan"]
    return random.choice(nombres)


def generar_clase():
    clases = ["Guerrero", "Mago", "Arquero", "Sanador", "ninja"]
    return random.choice(clases)


def generar_hp():
    return random.randint(80, 120)


def mostrar_fecha():
    fecha = datetime.now()
    print(" La Fecha es:", str(fecha.day) + "/" + str(fecha.month) + "/" + str(fecha.year))


print("=== GENERADOR DE AVENTURAS ===")
mostrar_fecha()

print()
print("=== Heroes Generados ===")

for i in range(1, 4):
    nombre = generar_nombre()
    clase = generar_clase()
    hp = generar_hp()

    print("Heroe", i, ":", nombre, "| Clase:", clase, "| HP:", hp)