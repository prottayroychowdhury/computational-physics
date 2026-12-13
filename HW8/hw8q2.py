import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

m0, r = 45.93e-3, 21.34e-3
rho, C = 1.22, 0.47
pi, g = np.pi, 9.81
c_s = 343

def plot_trajectory(m=m0, v=100, theta=pi/6):
    
    def rhs(t, X):
        x1, x2, v1, v2 = X
        A = (-pi*r**2*rho*C/(2*m))*np.sqrt(v1**2 + v2**2)
        return np.array([v1, v2, A*v1, -g+A*v2])

    T = 2*v*np.sin(theta)/g
    X0 = np.array([0,0,v*np.cos(theta),v*np.sin(theta)])
    sol = solve_ivp(rhs, [0, T], X0, atol = 1e-12, rtol = 1e-9)
    x, y = sol.y[0, :], sol.y[1,:]
    plt.plot(x, y, label = f'm = {np.round(m*1000,0)} grams')
    
def plot_vs_angle(N=1000):
    m, v = m0, c_s/2
    angles = np.linspace(0,pi/2,N)
    R = np.zeros(N)
    
    def rhs(t, X):
        x1, x2, v1, v2 = X
        A = (-pi*r**2*rho*C/(2*m))*np.sqrt(v1**2 + v2**2)
        return np.array([v1, v2, A*v1, -g+A*v2])
    
    def ground(t, X):
        return X[1]
    ground.terminal = True
    ground.direction = -1
    
    for i in range(len(angles)):
        theta = angles[i]
        T_max = 2*v*np.sin(theta)/g
        X0 = np.array([0,0,v*np.cos(theta),v*np.sin(theta)])
        sol = solve_ivp(rhs, [0, T_max], X0, events = ground, rtol = 1e-9, atol = 1e-12)
        x, y = sol.y[0], sol.y[1]
        R[i] = x[-1]
    
    j = np.argmax(R)
    print(angles[j]*180/pi, R[j])
    plt.plot(angles, R)
    plt.xlabel('Launch angle $\Theta$'); plt.ylabel('Horizontal range (m)'); plt.title('Range of a golf ball launched at mach 0.5')
    
    plt.show()  
    
def main():
    '''plt.figure()
    plot_trajectory()
    plt.xlabel('Horizontal displacement (m)'); plt.ylabel('Vertical displacement (m)'); plt.title('Trajectory of a standard golf ball ($v_0$ = 100 $ms^{-1}$, $\Theta$ = $30^\circ$)')
    plt.ylim(0,50); plt.show()   
    
    Masses = np.linspace(10e-3, 100e-3, 10)
    plt.figure(figsize = (10,6))
    for mass in Masses:
        plot_trajectory(m=mass)
    plt.xlabel('Horizontal displacement (m)'); plt.ylabel('Vertical displacement (m)'); plt.title('Trajectories of golf balls of various masses ($v_0$ = 100 $ms^{-1}$, $\Theta$ = $30^\circ$)')
    plt.ylim(0,80), plt.legend(); plt.show()'''
    
    plot_vs_angle(N=500)
    #optimal angle and range: 29.03807615230461, 246.86567228607117
    
main()
    