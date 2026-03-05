#Rhenzo Gómez - 2026-05-03

# Pedimos el número (lo convertimos a int para que sea un número entero)
n = int(input("Ingresá un número: "))

print("Ingresaste el número:", n)

#creamos una variable para almacenar la suma total
suma = 0

# Recorremos desde el 1 hasta n utilizando un ciclo for
#  y sumamos cada número a la variable suma
for i in range(1, n + 1):
    suma = suma + i

print("La suma total es:", suma)