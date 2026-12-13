import numpy as np
import matplotlib.pyplot as plt

pi = np.pi

def func1(X,Y):
    Z = np.sin(2*X + 1) * np.sin(3*Y - pi/4)
    return Z

def func2(X,Y):
    return func1(X,Y) ** 5

def plot(xres, yres, func):
    theta = np.linspace(0, 2*pi, xres)
    omega = np.linspace(0, 2*pi, yres)
    X, Y = np.meshgrid(theta, omega)
    Z = func(X,Y)
    
    plt.figure()
    plt.imshow(Z, extent=[theta.min(), theta.max(), omega.min(), omega.max()], origin = 'lower', cmap = 'coolwarm', interpolation = 'nearest')
    plt.xlabel('θ')
    plt.ylabel('ω')
    
    if func == func1:
        plt.title('f(θ,ω) = sin(2θ + 1)sin(3ω - π/4)')
    if func == func2:
        plt.title('f(θ,ω) = (sin(2θ + 1)sin(3ω - π/4))^5')
                          
    for theta in [np.pi/4 - 0.5, 5*np.pi/4 - 0.5]:
        plt.axvline(theta, color="green", ls="--", alpha=0.5)
    for omega in [np.pi/4, 11*np.pi/12, 19*np.pi/12]:
        plt.axhline(omega, color="green", ls="--", alpha=0.5)
    for theta in [3*np.pi/4 - 0.5, 7*np.pi/4 - 0.5]:
        plt.axvline(theta, color="yellow", ls="--", alpha=0.5)
    for omega in [7*np.pi/12, 5*np.pi/4, 23*np.pi/12]:
        plt.axhline(omega, color="yellow", ls="--", alpha=0.5)
        
    plt.show()
    
def main():
    plot(18, 30, func1)
    plot(18, 30, func2)
    plot(521, 601, func1)
    plot(521, 601, func2)
    
main()