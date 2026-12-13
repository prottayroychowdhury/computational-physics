import numpy as np
import matplotlib.pyplot as plt
from functools import reduce

def f(x):
    X = np.asarray(x)
    return np.sqrt(1 - X**2)

def integrate_with_np_sum(func, lower, upper, N):
    dx = (upper - lower) / N
    X = np.linspace(lower, upper, N + 1)
    area = func(X[:-1]) * dx
    return np.sum(area)

def integrate_with_for_loop(func, lower, upper, N):
    dx = (upper - lower)/N
    integral = 0
    for i in range(0,N):
        curr = func(lower + i * dx)
        integral += curr * dx
    return integral

def integrate_with_while_loop(func, lower, upper, N):
    dx = (upper - lower)/N
    integral = 0
    i = 0
    while i < N:
        curr = func(lower + i * dx)
        integral += curr * dx
        i+=1
    return integral

def integrate_with_map_reduce(func, lower, upper, N):
    dx = (upper - lower)/N
    X = map(lambda i: lower + dx * i, range(N)) 
    area = map(lambda x: func(x) * dx, X)
    integral = reduce(lambda cumsum, point: cumsum + point, area, 0)
    return integral
    
    
print(integrate_with_np_sum(f, -1, 1, 1000000))
print(integrate_with_for_loop(f, -1, 1, 1000000))
print(integrate_with_while_loop(f, -1, 1, 1000000))
print(integrate_with_map_reduce(f, -1, 1, 1000000))
print(np.pi/2)