import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

g = 9.8
m, l = 1, 0.4

def rhs(t, X):
    th1, th2, w1, w2 = X
    D = 3 - np.cos(2*th1 - 2*th2)

    w1_dot = -(w1**2 * np.sin(2*th1 - 2*th2) + 2*w2**2 * np.sin(th1 - th2) + (g/l)*(np.sin(th1 - 2*th2) + 3*np.sin(th1))) / D
    w2_dot = (4*w1**2 * np.sin(th1 - th2) + w2**2 * np.sin(2*th1 - 2*th2) + 2*(g/l)*(np.sin(2*th1 - th2) - np.sin(th2))) / D

    return np.array([w1, w2, w1_dot, w2_dot])

def energy(th1, th2, w1, w2):
    return m * l**2 * (w1**2 + 0.5 * w2**2 + w1 * w2 * np.cos(th1 - th2)) - m*g*l * (2*np.cos(th1) + np.cos(th2))
    
def plot():
    sol = solve_ivp(rhs, (0, 100), np.array([np.pi/2, np.pi/2, 0, 0]), rtol = 1e-8, atol = 1e-10)
    t, th1, th2, w1, w2 = sol.t, sol.y[0], sol.y[1], sol.y[2], sol.y[3]
    
    E = energy(th1, th2, w1, w2)
    plt.plot(t, E)
    plt.xlabel("Time (s)"), plt.ylabel("Energy (J)"), plt.title("Energy of the double pendulum")
    plt.show()
    plt.ylim(0, E[0])
    print(np.max(np.abs((E - E[0]))))
    
plot()
#Max energy deviation: 2.1904381587887768e-08 J

from matplotlib.animation import FuncAnimation

def animate():
    t = np.linspace(0, 20, 600)

    sol = solve_ivp(
        rhs, (0, 20),
        [np.pi/2, np.pi/2, 0, 0],
        t_eval=t,
        rtol=1e-8,
        atol=1e-10
    )

    th1, th2 = sol.y[0], sol.y[1]

    x1 = l*np.sin(th1)
    y1 = -l*np.cos(th1)
    x2 = x1 + l*np.sin(th2)
    y2 = y1 - l*np.cos(th2)

    fig, ax = plt.subplots()
    ax.set_xlim(-2.2*l, 2.2*l)
    ax.set_ylim(-2.2*l, 2.2*l)
    ax.set_aspect("equal")
    ax.set_title("Double Pendulum Animation")
    ax.grid()

    line, = ax.plot([], [], 'o-', lw=2)
    trail, = ax.plot([], [], '-', alpha=0.4)

    def update(i):
        line.set_data([0, x1[i], x2[i]],
                      [0, y1[i], y2[i]])
        trail.set_data(x2[:i+1], y2[:i+1])
        return line, trail

    ani = FuncAnimation(
        fig, update,
        frames=len(t),
        interval=1000/30,
        blit=True
    )

    ani.save("double_pendulum.gif", writer="pillow", fps=30)
    plt.show()

animate()

