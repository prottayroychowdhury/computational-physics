import numpy as np
import random
import matplotlib.pyplot as plt

e_vals = [0, 0.5, 0.75, 0.95]

def M_from_E(E, e):
    if not 0 <= E <= 2*np.pi or not 0 <= e <= 1:
        raise Exception('Invalid range')
    return E - e * np.sin(E)

def E_from_M(M, e):
    if not 0 <= M <= 2*np.pi or not 0 <= e <= 1:
        raise Exception('Invalid range')
    
    def f(E):
        return M - E + e * np.sin(E)
    def df_dE(E):
        return e * np.cos(E) - 1
    
    E_guess = np.pi
    E_curr = E_guess - f(E_guess)/df_dE(E_guess)
    
    while np.abs(E_guess - E_curr) > 1e-5:
        E_guess = E_curr
        E_curr = E_guess - f(E_guess)/df_dE(E_guess)
    return E_curr

def test_validity(E, e):
    if not 0 <= E <= 2*np.pi or not 0 <= e <= 1:
        raise Exception('Invalid range')
    return np.round(E_from_M(M_from_E(E, e), e), 3) == np.round(E, 3)

def plot_M_from_E():
    plt.figure()
    E_vals = np.linspace(0.1, 2*np.pi-0.1, 12)
    for e in e_vals:
        M_vals = np.array([M_from_E(E, e) for E in E_vals])
        plt.scatter(E_vals, M_vals, label = f'e = {e}')
    plt.ylabel('M (radians)')
    plt.xlabel('E (radians)')
    plt.title('Mean Anomaly vs Eccentric Anomaly of a Keplarian Orbit')
    plt.legend()
    plt.show()
    
def plot_E_from_M():
    plt.figure()
    M_vals = np.linspace(0.1, 2*np.pi-0.1, 12)
    for e in e_vals:
        E_vals = np.array([E_from_M(M, e) for M in M_vals])
        plt.scatter(M_vals, E_vals, label = f'e = {e}')
    plt.xlabel('M (radians)')
    plt.ylabel('E (radians)')
    plt.title('Eccentric Anomaly vs Mean Anomaly of a Keplarian Orbit')
    plt.legend() 
    plt.show()

plot_M_from_E()
plot_E_from_M()
      
    