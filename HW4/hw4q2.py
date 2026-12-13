import numpy as np
from scipy.integrate import fixed_quad

c = 299_792_458.0
h_bar = 1.0545718176461565e-34
k_B = 1.380649e-23
pi = np.pi

pref = k_B**4 / (4 * (pi*c)**2 * (h_bar)**3)

def f(z):
    Z = np.asarray(z)
    return Z**3/((np.exp(Z/(1-Z)) - 1)*(1-Z)**5)

def integrate_trapezoid(func, low, high, N):
    Z = np.linspace(low,high,N+1)
    Y = f(Z)
    h = (high-low)/N
    s = Y[0] + Y[-1]
    for i in range(1, N):
        s += 2*Y[i]
    integral = 0.5 * h * s
    return integral

def main():
    T2 = integrate_trapezoid(f, 1e-10, 1-1e-10, 100000)
    T1 = integrate_trapezoid(f, 1e-10, 1-1e-10, 50000)
    error_estimate = 1/3 * np.abs(T2-T1)
    sigma = pref * T2
    print(T2, sigma, error_estimate)

main()

'''Output:
6.493939402266833 5.670374419184434e-08 2.6645352591003757e-15
'''

