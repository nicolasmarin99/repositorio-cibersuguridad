
import socket

objetivo="127.0.0.1"

def revisar_puertos(puerto):
    telefono = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
    telefono.settimeout(1)

    resultado = telefono.connect_ex((objetivo,puerto))

    if puerto == 0:
        print("puerto: ", puerto, "puerto abierto")
        telefono.close()

for puerto in range(1,100):
    revisar_puertos(puerto)

