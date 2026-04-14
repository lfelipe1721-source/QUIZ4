def calcular_dano(ataque, defensa): 
    dano = ataque - defensa

    if dano < 0:
        return 0
    else:
        return dano


def aplicar_dano(hp_actual, dano):
    nuevo_hp = hp_actual - dano 

    if nuevo_hp < 0:
        return 0
    else:
        return nuevo_hp

def mostrar_estado(nombre, hp, hp_max=100):
    print(nombre + ": " + str(hp) + "/" + str(hp_max))

def realizar_ataque(atacante, defensor, dano):
    print(atacante + " ataca a " + defensor + " por " + str(dano) + " de dano")

hp_heroe = 100
hp_enemigo = 50

print("===Estado Inicial=== ")
mostrar_estado("Heroe", hp_heroe)
mostrar_estado("Enemigo", hp_enemigo)


print()
dano_heroe = calcular_dano(ataque=25, defensa=10)
realizar_ataque("Heroe", "Enemigo", dano_heroe)
hp_enemigo = aplicar_dano(hp_enemigo, dano_heroe)
mostrar_estado("Enemigo", hp_enemigo)

print()
realizar_ataque("Heroe", "Enemigo", dano_heroe)
hp_enemigo = aplicar_dano(hp_enemigo, dano_heroe)
mostrar_estado("Enemigo", hp_enemigo)

















