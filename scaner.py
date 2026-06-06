
import socket

servicios ={80:"http",
            443:"https",
            22:"ssh",
            21:"tranferencia de archivos",
            25:"correo",
            8080:"prueba"
            }

objetivo="127.0.0.1"

def revisar_puertos(puerto):
    telefono = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
    telefono.settimeout(1)

    resultado = telefono.connect_ex((objetivo,puerto))

    if resultado == 0:
        nombre=servicios.get(puerto,"desconocido")
        print("puerto: ", puerto, "puerto abierto")
        telefono.close()

for puerto in range(1,1000):
    revisar_puertos(puerto)