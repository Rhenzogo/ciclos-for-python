#Rhenzo Gómez - 2026-05-03
suma_notas = 0

# Usamos range(5) para que el bucle se repita 5 veces
#pedimos 5 notas y las guardamos en n1
#sumamos cada nota a la variable suma_notas en cada ciclo para obtener el total de las notas
for n in range(1, 6):
    nota = float(input(f"Introduce la nota número {n}: "))
    suma_notas += nota

print(f"La suma de las notas es: {suma_notas}")
promedio = int(suma_notas / 5)
print(f"El promedio de las notas es: {promedio}")