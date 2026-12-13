import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import fixed_quad

def f(x):
    X = np.asarray(x)
    return X**4 - 2*X + 1

exact = 4.4

def trapezoid_integrate(func, lower, upper, N):
    def integrate(n):
        X = np.linspace(lower, upper, n+1)
        Y = func(X)
        dx = (upper - lower)/N
        summ = Y[0] + Y[-1]
        for y in Y[1:N]:
            summ += 2*y
        return 1/2 * dx * summ
        
    I2 = integrate(N)
    I1 = integrate(N//2)
    error_est = 1/3 * np.abs(I2 - I1)
    error = np.abs(exact - I2)/exact
    return I2, error_est, error

print(trapezoid_integrate(f, 0, 2, 20))


    
    
