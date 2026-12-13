import numpy as np
import matplotlib.pyplot as plt

N = 6

def f(x):
    return np.sqrt(np.maximum(0, 1 - x**2))

def plot_diagram():
    edges = np.linspace(-1, 1, N + 1)
    x = np.linspace(-1, 1, 500)
    plt.plot(x, f(x), "k", linewidth=2, label="Semicircle")

    midpoints = (edges[:-1] + edges[1:]) / 2
    plt.stairs(f(midpoints), edges, baseline=0, color="orange", label="Midpoint")
    plt.plot(edges, f(edges), "o--", color="blue", label="Trapezoid")

    for i in range(0, N, 2):
        points = edges[i:i+3]
        coefficients = np.polyfit(points, f(points), 2)
        local_x = np.linspace(points[0], points[-1], 100)
        plt.plot(local_x, np.polyval(coefficients, local_x),
             color="green", linestyle=":",
             label="Simpson" if i == 0 else None)
        
    ax = plt.gca()
    ax.set_xticks([])
    ax.set_yticks([])

    for spine in ax.spines.values():
        spine.set_visible(False)
    
    ax.set_aspect("equal")
    plt.legend()
    plt.tight_layout()
    plt.show()
    
plot_diagram()