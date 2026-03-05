#Rhenzo Gómez - 2026-05-03
# Pedimos la palabra y la pasamos a minúsculas para facilitar la cuenta
palabra = input("Introduce una palabra: ")

vocales = "aeiou"

#agregamos un contador para contar las vocales
contador = 0

# Recorremos cada letra de la palabra con for in letra 
# in palabra y si la letra es una vocal, incrementamos el contador
for letra in palabra:
    if letra in vocales:
        contador += 1
#imprimimos el resultado con fstring para mostrar la palabra 
#y el número de vocales que tiene dentro de las llaves
print(f"La palabra '{palabra}' tiene {contador} vocales.")