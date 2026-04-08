#input: Captura lo que ingrese el usuario y lo convierte en una variable
nombre = input("Ingrese su nombre: ")
apellido = input("Ingrese su apellido: ")
seccion = input("Ingrese su Código-sección: ")
sede = input("Ingrese su sede: ")

#Print: imprime lo escrito ademas de imprimir los datos ubicados dentro de las variables 

print("\n--- Información Registrada ---")
print(f"Nombre: {nombre} {apellido}")
print(f"Sección: {seccion}")
print(f"Sede: {sede}")
