import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

l, C, omega = 0.1, 2, 5
g = 9.8
omega_r = np.sqrt(g/l)


def rhs1(t, X):
    x, v = X[0], X[1]
    v_dot = -g/l * np.sin(x) + C * np.cos(x) * np.sin(omega * t)
    return np.array([v, v_dot])

def rhs2(t, X):
    x, v = X[0], X[1]
    v_dot = -g/l * np.sin(x) + C * np.cos(x) * np.sin(omega_r * t)
    return np.array([v, v_dot])

def plot():
    sol1 = solve_ivp(rhs1, (0, 100), np.array([0,0]), method = 'RK45')
    t, theta = sol1.t, sol1.y[0]
    
    plt.figure(figsize = (10,5))
    plt.plot(t, theta)
    plt.xlabel('Time (s)'); plt.ylabel('Angular displacement (radians)'); plt.title('Motion of the nonlinear driven oscillator ($\omega$ = 5 rad/s)')
    plt.show()
    
    sol2 = solve_ivp(rhs2, (0, 100), np.array([0,0]), method = 'RK45')
    t, theta = sol2.t, sol2.y[0]
    
    plt.figure(figsize = (10,5))
    plt.plot(t, theta)
    plt.xlabel('Time (s)'); plt.ylabel('Angular displacement (radians)'); plt.title('Motion of the nonlinear driven oscillator in resonance')
    plt.show()
    
plot()