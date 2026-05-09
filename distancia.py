import math as sqrt

x1 = float(input("digite a coordenada x1: "))
y1 = float(input("digite a coordenada y1: "))
x2 = float(input("digite a coordenada x2: "))
y2 = float(input("digite a coordenada y2: "))

distancia = ((x2 - x1)*(x2 - x1) + (y2 - y1)*(y2 -y1));sqrt

print(f"a distancia entre os pontos é {distancia:.2f}")