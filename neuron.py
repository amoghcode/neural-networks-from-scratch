import math


class Neuron:
    #give each neuron values of w and b
    #z = wx + b
    #a = f(z)
    def __init__(self, w, b):
        self.w = w
        self.b = b

    def forward(self,x):
        z = (self.w)*x + self.b
        a = ((math.exp(z)) - 1)/((math.exp(z)) + 1)
        return a

    