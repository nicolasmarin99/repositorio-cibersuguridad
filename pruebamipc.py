import socket

objetivo="192.168.56.1"


def revisar_puertos(puertos):
    telefono=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
    telefono.settimeout(0.5)

    resultado=telefono.connect_ex((objetivo,puertos))

    if resultado == 0:
        print("puerto: ", puertos, "abierto")
    else:
        print("puerto cerrado")
    
    telefono.close()

for puertos in range (1,201):
    revisar_puertos(puertos)