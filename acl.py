#Try: Sirve para intentar ejecutar el codigo
try:
    acl_num = int(input("Introduzca el número de ACL IPv4: "))
#La siguiente linea permite verificar si la acl es Estandar si el numero ingresado esta
#dentro del rango    
    if 1 <= acl_num <= 99 or 1300 <= acl_num <= 1999:
        print(f"La ACL {acl_num} es una ACL Estándar.")
#La siguiente line permite verificar si la acl es extendida de la misma manera
    elif 100 <= acl_num <= 199 or 2000 <= acl_num <= 2699:
        print(f"La ACL {acl_num} es una ACL Extendida.")
#Si el numero ingresado no concuerda con ningun utilizando el comando else respondera 
#con un mensaje de error
    else:
        print("El número no corresponde a una lista de acceso conocida.")
except ValueError:
    print("Error: Por favor ingrese un número entero.")
