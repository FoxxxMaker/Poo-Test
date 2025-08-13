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