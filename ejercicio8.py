#Rhenzo Gómez - 2026-05-03
# Pedimos el número de escalones
n = int(input("Introduce la altura de la escalera (N): "))

# El bucle va de 1 hasta N
for i in range(1, n + 1):
# Multiplicamos el asterisco por el número de fila actual
# En cada iteración, imprimimos una línea con un número de asteriscos igual al número de la fila actual
    print("*" * i)
