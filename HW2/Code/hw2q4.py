import numpy as np
import matplotlib.pyplot as plt
import time
from multiprocessing import Pool

def f(x):
    X = np.asarray(x)
    return np.sqrt(1 - X**2)

def integrate(N):
    t = time.perf_counter()
    N = int(N)
    X = np.linspace(-1, 1, N)
    Y = f(X)

    h = 2 / (N - 1)
    integral = h * np.sum(Y[1:])
    time_taken = time.perf_counter() - t

    error = abs(np.pi / 2 - integral)
    return np.array([integral, error, time_taken])

def plotter():
    N = np.logspace(1, 9, 9, dtype=int)

    with Pool() as pool:
        data = np.array(pool.map(integrate, N))
    error = data[:,1]
    time = data[:,2]
    
    plt.figure()
    plt.plot(N,error,"bx-")
    plt.title("Absolute Error in a Numerical Integral vs Number of points")
    plt.xscale("log")
    plt.yscale("log")
    plt.xlabel("N")
    plt.ylabel("Error")
    plt.tight_layout()
    
    plt.figure()
    plt.plot(N,time,"ro-")
    plt.title("Computation Time vs Number of points for a Numerical Integral")
    plt.xscale("log")
    plt.yscale("log")
    plt.xlabel("N")
    plt.ylabel("Time(s)")
    plt.tight_layout()
    
    plt.show()

if __name__ == "__main__":
    plotter()
    
    
    
        
        
