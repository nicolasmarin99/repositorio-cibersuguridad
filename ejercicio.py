
puntaje = 0

contraseña="AAAA111"
tiene_numero=False
tiene_mayuscula=False

if len(contraseña) >= 8:
    puntaje+=1

for c in contraseña:
    if c.isdigit():
        tiene_numero=True
    if c.isupper():
        tiene_mayuscula=True


if tiene_numero:
     puntaje +=1
if tiene_mayuscula:
    puntaje += 1

if puntaje == 3:
    print("Contraseña fuerte")
elif puntaje == 2:
    print("Contraseña media")
else:
    print("Contraseña débil")
