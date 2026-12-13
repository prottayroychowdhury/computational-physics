import numpy as np
from numpy import sin, cos
import matplotlib.pyplot as plt

def func1(x):
    return np.abs(1 - (sin(x)**2 + cos(x)**2))

def func2(x):
    return np.abs(sin(2*x) - 2*sin(x)*cos(x))

def func3(x):
    return np.abs(cos(2*x) - cos(x)**2 + sin(x)**2)

x = np.logspace(1, 5, 100)

def plot(func, name):
    plt.plot(np.log10(x), func(x))
    plt.yscale('log')
    plt.xlabel('log(θ)')
    plt.ylabel('δ(θ)')
    plt.title(name)
    plt.tight_layout()
    plt.show()
    
def main():
    plot(func1, "δ(θ) = |1 - sin^2(θ) + cos^2(θ)|")
    plot(func2, "δ(θ) = |sin(2θ) - 2sin(θ)cos(θ)|")
    plot(func3, "δ(θ) = |cos(2θ) - cos^(θ) + sin^2(θ)|")
    
main()