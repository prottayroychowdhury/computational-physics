import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

sig, r, b = 10, 28, 8/3
X0 = np.array([0,1,0])
t_start, t_stop = 0, 50

def rhs(t, X):
    x, y, z = X[0], X[1], X[2]
    X_new = np.array([sig * (y-x), r*x - y -x*z, x*y - b*z])
    return X_new

def plots():
    sol = solve_ivp(rhs, (t_start, t_stop), X0, method = 'RK45')
    t, x, y, z = sol.t, sol.y[0], sol.y[1], sol.y[2]
    
    plt.figure()
    plt.plot(t, y)
    plt.xlabel("t"); plt.ylabel("y"); plt.title("y-coordinate of the solution to the Lorenz equations")
    plt.show()
    
    plt.figure()
    plt.plot(x, z)
    plt.xlabel("x"); plt.ylabel("z"); plt.title("The strange attractor of the Lorenz equations")
    plt.show()
    
plots()