import turtle
import math

# Definición de la función que calcula las coordenadas para el corazón
def corazon(t):
    x = 16 * math.sin(t) ** 3
    y = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)
    return x, y

# Configuración inicial del entorno de turtle
t = turtle.Turtle()
t.speed(0)  # Velocidad máxima de dibujo
turtle.bgcolor("black")  # Fondo negro para contraste

# Configuración del color de las líneas
t.color("white")

# Dibujo del corazón usando líneas rectas
num_lines = 100
for i in range(num_lines):
    angle1 = 2 * math.pi * i / num_lines
    angle2 = 2 * math.pi * (i + 1) / num_lines
    x1, y1 = corazon(angle1) * 20, 8
    x2, y2 = corazon(angle2) * 20,8
    t.penup()
    t.goto(x1, y1)
    t.pendown()
    t.goto(x2, y2)

# Escribir un mensaje en el centro del corazón
t.penup()
t.goto(-75, -40)
t.pendown()
t.color("gold")
t.write("I LOVE YOU", False, "left", ("Arial", 30, "bold"))

# Finalización del dibujo
t.hideturtle()
turtle.done()
