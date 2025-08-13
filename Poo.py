# primeiramente, importaremos a biblioteca turtle

import turtle

# logo após, criaremos uma classe chamada Figura

class Figura:
    def __init__(self, cor, forma):
        self.t = turtle.Turtle()
        self.t.color(cor)
        self.t.shape(forma)

    def movintacao(self, x, y):
        self.t.penup()
        self.t.goto(x, y)
        self.t.pendown()
        
    # def desenhar(self, ):

#classe de criação de um quadrado.
class QuadradoRedondo(Figura):
    def dese(self, tamanho):
        for _ in range(4):
            self.t.forward(tamanho)
            self.t.right(90)

#classe de criação de um triângulo.
class Triangulo(Figura):
    def dese(self, tamanho):
        for _ in range(3):
            self.t.forward(tamanho)
            self.t.right(120)

# classe de criação de um circulo.

class Circulo(Figura):
    def dese(self, raio):
        self.t.circle(raio)

# classe de criação de um hexágono.
class Hexagono(Figura):
    def dese(self, tamanho):
        for _ in range(6):
            self.t.forward(tamanho)
            self.t.right(60)


# agora, criaremos os objetos específicos para cada forma geométrica.

# Circulo

circulo = Circulo("blue", "turtle")
circulo.movintacao(10, 0)
circulo.dese(50)

# Triangulo

triangulo = Triangulo("red", "turtle")
triangulo.movintacao(50, -50)
triangulo.dese(40)

# quadrado

quadrado = QuadradoRedondo("brown", "turtle")
quadrado.movintacao(-10, -10)
quadrado.dese(50)

# Extra:  Hexágono
hexagono = Hexagono("green", "turtle")
hexagono.movintacao(-50, 50)
hexagono.dese(60)

turtle.done() #trabalho finalizado.