import numpy as np
import matplotlib.pyplot as plt

def step(x, v, a, dt):
    v_half = v + a(x)*dt/2
    x_new = x + v_half*dt
    v_new = v_half + a(x_new)*dt/2
    return x_new, v_new

def	integrate(a, x0, v0, N, dt):
    if np.isscalar(x0) and np.isscalar(v0):
        k = 1
    elif len(x0) == len(v0):
        k = len(x0)
    else:
        raise Exception("x and v must have the same dimensions")
    
    t = np.arange(N+1)*dt
    x, v = np.zeros((N+1, k)), np.zeros((N+1, k))
    x[0], v[0] = x0, v0
    
    for i in range(N):
        x[i+1], v[i+1] = step(x[i], v[i], a, dt)
        
    return t, x, v

