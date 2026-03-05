#Rhenzo Gómez - 2026-05-03
productos = 0

# El bucle se repite n veces, donde n es el número de productos que el usuario desea ingresar
n = int(input("¿Cuántos productos deseas ingresar? "))
for i in range(n):
# Pedimos al usuario que introduzca el precio de cada producto y lo convertimos a float para permitir decimales
#sumamos 1 a i para mostrar el número del producto actual en el mensaje de entrada, ya que i comienza en 0
    precio = float(input(f"Introduce el precio del producto {i + 1}: "))
# Sumamos el precio de cada producto a la variable productos para obtener el total a pagar al final del bucle
    productos += precio

print(f"\nEl total a pagar por los {n} productos es: {productos}")
