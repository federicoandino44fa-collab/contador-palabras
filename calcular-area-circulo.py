# Paso 1 : Solicitar al ususrio que ingrese el radio del circulo.
import math


radio = float(input("Por favor ingrese el radio del circulo"))
# Paso 2: Calcular el area del circulo ultizando la formula Area = pi * radio al cuadrado
area = math.pi * (radio**2)
# Paso 3: Mosrar al usuario el area calculada

print("El area del circulo con radio",radio, "es: ", area)