#Llamamos a la ruta de myfile.json y se guarda en una variable
ruta_archivo = '/home/devasc/labs/devnet-src/parsing/myfile.json'
import json
#llamamos la ruta con la variable creada antes
with open(ruta_archivo, 'r') as json_file:
    ourjson = json.load (json_file)
#Se imprime lo pedido
print("El token respectivo es:", ourjson['access_token'])
print("Tiempo restante antes de que caduque:", ourjson['expires_in'], "segundos")
