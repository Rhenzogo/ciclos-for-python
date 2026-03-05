#Rhenzo Gómez - 2026-05-03
num = int(input("¿De qué número quieres la tabla?: "))

print(f"\n--- Tabla del {num} ---")

# Usamos for para recorrer del 1 al 10
for i in range(1, 11):
    resultado = num * i
    print(f"{num} x {i} = {resultado}")
    
