import numpy as np
import matplotlib.pyplot as plt

def u(i,j, n): #my definition of u, 1-based indexing instead of 0-based like the textbook
    return j + (i-1)*n

def is_corner(u, n):
    if u == 1 or u == n or u == n**2 or u == n**2 - n + 1:
        return True
    return False

def is_side(u, n):
    if is_corner(u, n):
        return False
    elif 1 < u < n:
        return True
    elif (n**2 - n + 1) < u < n**2:
        return True
    elif u % n == 0 or u % n == 1:
        return True
    else:
        return False
   
def neighbors(u, n):
    #corners
    if u == 1:
        return (2, n+1)
    elif u == n:
        return (n-1, 2*n)
    elif u == n**2:
        return (n**2 - n, n**2 - 1)
    elif u == n**2 - n + 1:
        return (n**2 - n + 2, n**2 - 2*n + 1)
    
    #sides
    if is_side(u, n):
        if 1 < u < n:
            return (u-1, u+1, u+n)
        elif (n**2 - n + 1) < u < n**2:
            return (u-1, u+1, u-n)
        elif u % n == 0:
            return (u+n, u-n, u-1)
        elif u%n == 1:
            return (u+n, u-n, u+1)
    
    #interior
    else:
        return (u-1, u+1, u-n, u+n)
    
def create_L(n):
    if n == 1:
        return np.array([[0]])

    L = np.zeros((n**2, n**2))
    for u in range(1, n**2 + 1):
        neigh = neighbors(u, n)
        L[u-1, u-1] = -1 * len(neigh)
        for v in neigh:
            L[u-1, v-1] = 1
    return L

def frequencies(n):
    L = create_L(n)
    eigvals = np.linalg.eigvalsh(L)
    for i in range(0, n**2):
        if -1*eigvals[i] < 1e-15:
            eigvals[i] = 0
    return np.sqrt(-1*eigvals)

def plot_first_excited_state(n):
    L = create_L(n)
    eigvals, eigvects = np.linalg.eigh(L)
    freq = np.sqrt(-1*eigvals[-2])
    displacements = eigvects[:,-2]
    
    X = np.zeros((n,n))
    for i in range(0, len(displacements)):
        X[i//n, i%n] = displacements[i]

    plt.imshow(X, extent=[0, n, n, 0], cmap = 'coolwarm', interpolation = 'nearest')
    plt.xlabel("Horizontal index i")
    plt.ylabel("Vertical index j")
    plt.title(f"Density map for the the first excited state of a {n}x{n} lattice")
    plt.show()

def plot_all_excited_states(n, panel_size=1.5):
    eigvals, eigvects = np.linalg.eigh(create_L(n))
    eigvals[-1] = 0
    freq = np.sqrt(-1*eigvals)
    plt.figure(figsize=(n * panel_size, n * panel_size))

    for i in range(0, n**2):
        X = eigvects[:, n**2 - 1 - i].reshape(n,n) 
        omega = freq[n**2 - 1 - i]
        limit = np.max(np.abs(X))
        plt.subplot(n, n, i+1)
        plt.imshow(X, vmin = -limit, vmax = limit, cmap = 'coolwarm', interpolation = 'nearest')
        plt.title(f"ω={np.round(omega,3)}", fontsize=7)
        plt.axis("off")
        
    plt.tight_layout()
    plt.show()
    
def main():
    #print(frequencies(4))
    #plot_first_excited_state(4)
    #plot_first_excited_state(50)
    plot_all_excited_states(4)

main()

'''Frequency output: [ 2.61312593  2.32684627  2.32684627  2.          2.          2.
  1.84775907  1.84775907  1.60803807  1.60803807  1.41421356  1.41421356
  1.0823922   0.76536686  0.76536686 -0.        ]'''
