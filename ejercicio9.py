#Rhenzo Gómez - 2026-05-03
#inicializamos las variables contadores
positivos = 0
negativos = 0
ceros = 0

# El bucle se repite 10 veces
for i in range(1, 11):
# Pedimos al usuario que introduzca un número y lo convertimos a float para permitir decimales    
    num = float(input(f"Introduce el número {i}: "))
#colocamos una estructura condicional para contar los números positivos, negativos y ceros y sumarlos a sus respectivos contadores    
    if num > 0:
        positivos += 1
    elif num < 0:
        negativos += 1
    else:
        ceros += 1
#imprimimos los resultados utilizando fstring para mostrar el número de positivos, negativos y ceros que se han contado en cada una de las variables contadoras
print(f"\nResultados:")
print(f"Positivos: {positivos}")
print(f"Negativos: {negativos}")
print(f"Ceros: {ceros}")
