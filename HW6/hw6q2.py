import numpy as np
import matplotlib.pyplot as plt

pi = np.pi
N = 1000

def dft(y):
    N = len(y)
    c = np.zeros(N//2 + 1, dtype = complex)
    for k in range(N//2 + 1):
        for n in range(N):
            c[k] += y[n]*np.exp(-2j*pi*k*n/N)
    return abs(c)

def square_wave(x):
    y = np.zeros_like(x)
    for i in range(len(x)):
        if x[i] < 500:
            y[i] = 1
        else:
            y[i] = -1
    return y

def sawtooth(x):
    return x
    
def modulated_sine(x):
    return np.sin(20*pi*x/N)*np.sin(pi*x/N) 
    
def dft_plot(func, name, k_lim = 500):
    x = np.arange(0, N)
    y = func(x)
    
    plt.figure(figsize = (7.5,5))
    plt.plot(dft(y))
    plt.xlabel('Frequency bin k')
    plt.ylabel('Amplitude')
    plt.xlim(0,k_lim)
    plt.yscale('log')
    plt.title(f'Discrete Fourier Transform of the {name}')
    plt.show()
    

#dft_plot(square_wave, 'Square Wave')
dft_plot(sawtooth, 'Sawtooth $y_n = n$')
dft_plot(modulated_sine, 'Modulated Sine Wave $y_n = sin(πn/N)sin(20πn/N)$')   