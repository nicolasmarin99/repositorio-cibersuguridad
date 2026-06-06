# 🔎 Escáner de Puertos en Python

Una herramienta de línea de comandos que analiza los puertos de una máquina objetivo e informa cuáles están **abiertos**. Desarrollada desde cero en Python como proyecto de aprendizaje en redes y seguridad.

> ⚠️ **Aviso de uso ético y legal**
> Esta herramienta es **únicamente con fines educativos**. Úsala **solo** sobre máquinas de tu propiedad o sobre sistemas para los que tengas **autorización explícita por escrito**. Escanear sistemas ajenos sin permiso es ilegal en muchos países (en Chile, lo sanciona la Ley 21.459 de delitos informáticos). El autor no se responsabiliza por usos indebidos.

---

## 📋 ¿Qué hace?

El programa recorre un rango de puertos (por defecto, del 1 al 1000) en una dirección IP objetivo e intenta establecer una conexión TCP con cada uno. Si la conexión tiene éxito, el puerto está abierto y se informa por pantalla. Los puertos cerrados se omiten para mantener la salida limpia.

Por defecto analiza `127.0.0.1` (localhost, es decir, tu propia máquina), lo que permite practicar de forma totalmente segura y legal.

## 🛠️ ¿Cómo funciona? (conceptos)

El escáner combina tres ideas fundamentales de programación y redes:

- **Sockets:** cada puerto se "consulta" creando un socket TCP que intenta conectarse, como un teléfono que marca a un número específico (IP + puerto) y espera a ver si alguien contesta.
- **Bucle:** se recorre el rango de puertos uno por uno de forma automática.
- **Timeout:** cada intento espera un máximo de 1 segundo, para no quedarse colgado en puertos que no responden.

Un puerto abierto representa un servicio activo escuchando en la máquina, y por tanto una posible vía de entrada: por eso identificarlos es el primer paso de cualquier evaluación de seguridad.

## ▶️ ¿Cómo se usa?

Requisitos: tener **Python 3** instalado.

1. Clona o descarga este repositorio.
2. Abre una terminal en la carpeta del proyecto.
3. Ejecuta:

```bash
python scaner.py
```

El programa mostrará los puertos abiertos encontrados en la máquina objetivo.

## 📂 Estructura del proyecto

```
repositorio-ciberseguridad/
├── README.md      # Este archivo
├── scaner.py      # El escáner de puertos
└── hola.py        # Primer programa de práctica
```

## 📚 ¿Qué aprendí construyendo esto?

- Cómo funcionan los **sockets** y las conexiones TCP en la práctica.
- La diferencia entre **definir** una función y **llamarla**.
- Cómo estructurar un programa separando la lógica en **funciones** reutilizables.
- Errores reales y cómo depurarlos: importaciones circulares (no nombrar un archivo igual que un módulo), el método correcto `settimeout()`, y la importancia de cerrar los sockets.
- El concepto de **superficie de ataque**: cada puerto abierto innecesario es un riesgo.

## 🚀 Próximas mejoras (ideas)

- [ ] Permitir elegir la IP y el rango de puertos desde la línea de comandos.
- [ ] Mostrar el nombre del servicio asociado a cada puerto abierto (ej. 80 → HTTP).
- [ ] Acelerar el escaneo revisando varios puertos en paralelo.

---

## 🔍 Ejemplo de uso real

Ejecuté el escáner contra mi propia máquina y detectó los siguientes puertos abiertos:

- **Puerto 135** — [¿qué servicio es? ¿para qué sirve?]
- **Puerto 139** — [¿qué servicio es? ¿para qué sirve?]

### ¿Qué significa esto desde el punto de vista de seguridad?

[Explica con tus palabras: ¿por qué tener puertos abiertos puede ser un riesgo?
¿Recuerdas el concepto de "superficie de ataque"? ¿Estos puertos son peligrosos
siempre, o depende del contexto (ej. en casa detrás de un router vs. en una empresa)?]

*Proyecto desarrollado como parte de mi formación en ciberseguridad.*
