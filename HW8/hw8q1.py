import numpy as np
import matplotlib.pyplot as plt
from leapfrog import integrate

g = 9.81
l = 1
pi = np.pi

def alpha(theta):
    return -(g/l)*np.sin(theta)

def main():
    w0 = np.array([k*0.2*np.sqrt(g/l) for k in range(0,13)])
    
    plt.figure(figsize = (10,6))
    for w_i in w0:
        t, th, w = integrate(alpha, 0, w_i, 10000, 0.001)  
        line, = plt.plot(th, w, label=fr'$\omega_0={w_i:.2f}$')
        
        if w_i >= 2*np.sqrt(g/l):
            plt.plot(-th, w, color=line.get_color())
            plt.plot(-th, -w, color=line.get_color())
            plt.plot(th, -w, color=line.get_color())
            
    x, y = np.array([-pi, pi]), np.array([0, 0])
    plt.scatter(x, y, color = 'red', marker = 'x')
    plt.xlabel('$\Theta$'); plt.ylabel('$\omega$ $(s^{-1})$'); plt.legend(); plt.title("Phase space of a rigid pendulum")
    plt.xlim(-2*pi, 2*pi); plt.ylim(-2.5*np.sqrt(g/l), 2.5*np.sqrt(g/l)); plt.grid(True)
    plt.show()
    
main()