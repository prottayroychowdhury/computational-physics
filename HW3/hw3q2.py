import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import fixed_quad

def f(x):
    X = np.asarray(x)
    return X**4 - 2*X + 1

exact = 4.4

def simpson_integrate(func, lower, upper, N):
    X = np.linspace(lower, upper, N + 1)
    Y = func(X)
    dx = (upper - lower) / N

    summ = Y[0] + Y[-1]
    summ += 4 * np.sum(Y[1:-1:2])
    summ += 2 * np.sum(Y[2:-1:2])

    integral = (dx / 3) * summ
    error = abs(integral - exact) / exact
    return integral, error

def quadrature_integrate(func, lower, upper, N):
    integral, _ = fixed_quad(func, lower, upper, n=N)
    error = abs(integral - exact) / exact
    return integral, error

print(simpson_integrate(f, 0, 2, 100))
print(quadrature_integrate(f, 0, 2, 100))


slices = np.arange(2, 102, 2)

simpson_errors = []
quadrature_errors = []

for N in slices:
    simpson_integral, simpson_error = simpson_integrate(f, 0, 2, N)
    quadrature_integral, quadrature_error = quadrature_integrate(f, 0, 2, N)
    simpson_errors.append(simpson_error)
    quadrature_errors.append(quadrature_error)

plt.figure(figsize=(8, 5))
plt.semilogy(slices, simpson_errors, "o-", label="Simpson's rule")
plt.semilogy(slices, quadrature_errors, "s-", label="Fixed Gaussian quadrature")
plt.xlabel("Number of slices / points")
plt.ylabel("Fractional error")
plt.title("Integration Error vs Number of Slices")
plt.grid()
plt.legend()
plt.show()