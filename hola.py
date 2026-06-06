print("hola este es mi primer programa")

def revisar_puerto(puerto):
    if puerto == 443:
        print("puerto: ", puerto, "trafico web seguro https")
    elif puerto == 80:
        print("puerto: ", puerto, "trafico de web sin cifrar")
    elif puerto == 22:
        print("puerto: ", puerto, "conexion remota")
    else:
        print("puerto: ",puerto, "puerto desconocido")

for p in range (20,24):
    revisar_puerto(p) 