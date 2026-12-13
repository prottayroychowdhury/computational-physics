import numpy as np
import matplotlib.pyplot as plt

M_sun = 1.00
M_J = 9.54e-4
R_J = 5.20
G = 4*(np.pi)**2
Ms = np.array([M_sun, M_J])

def acceleration(xs):
    r = xs[:3] - xs[3:6] 
    dist = np.linalg.norm(r)
    a_sun = (-G*M_J / dist**3) * r
    a_J = (G*M_sun / dist**3) * r
    return np.concatenate([a_sun, a_J])

def angular_momentum(ms, xs, vs):
    L_sun = ms[0] * np.linalg.cross(xs[:3], vs[:3])
    L_J = ms[1] * np.linalg.cross(xs[3:6], vs[3:6])
    return L_sun + L_J
    
def v_c(M, d):
    return np.sqrt(G*M/d)

def euler_step(x, v, a, dt):
    x_new = x + v*dt
    v_new = v + a(x)*dt
    return x_new, v_new

def leapfrog_step(x, v, a, dt):
    v_half = v + a(x)*dt/2
    x_new = x + v_half*dt
    v_new = v_half + a(x_new)*dt/2
    return x_new, v_new
    
def integrate(method, a, x0, v0, N, dt):
    if method == "Euler":
        func = euler_step
    elif method == "leapfrog":
        func = leapfrog_step
    else:
        raise Exception("Must choose a valid integration method")
    
    t = np.arange(N+1)*dt
    x, v, L = np.zeros((N+1, 6)), np.zeros((N+1, 6)), np.zeros((N+1, 3))
    x[0], v[0], L[0] = x0, v0, angular_momentum(Ms, x0, v0)
    
    for i in range(N):
        x[i+1], v[i+1] = func(x[i], v[i], a, dt)
        L[i+1] = angular_momentum(Ms, x[i+1], v[i+1])
    return t, x, v, L

def main():
    vJ0 = 0.9*v_c(M_sun, R_J)
    x0, v0 = np.array([0,0,0,R_J,0,0]), np.array([0,0,0,0,vJ0,0])
    t1, eX, eV, eL = integrate("Euler", acceleration, x0, v0, 10000, 0.01)
    t2, lX, lV, lL = integrate("leapfrog", acceleration, x0, v0, 10000, 0.01)
    x1, y1, x2, y2 = eX[:, 0], eX[:, 1], lX[:, 0], lX[:, 1]
    x3, y3, x4, y4 = eX[:, 3], eX[:, 4], lX[:, 3], lX[:, 4]
    L1, L2 = eL[:, 2], lL[:, 2]
    
    plt.figure()
    plt.plot(x1, y1, label = "Euler method")
    plt.plot(x2, y2, label = "Leapfrog method")
    plt.xlabel("x (AU)"); plt.ylabel("y (AU)"); plt.legend(); plt.title("Simulating the orbit of the sun for 100 years")
    
    plt.figure()
    plt.plot(x3, y3, label = "Euler method")
    plt.plot(x4, y4, label = "Leapfrog method")
    plt.xlabel("x (AU)"); plt.ylabel("y (AU)"); plt.legend(); plt.title("Simulating the orbit of Jupitar for 100 years")
    
    plt.figure(figsize = (8,5))
    plt.plot(t1, L1, label = "Euler method")
    plt.plot(t2, L2, label = "Leapfrog method")
    plt.xlabel("t (yrs)"); plt.ylabel("$L_z (M_{sun}AU/yr)$"); plt.legend(); plt.title("Total Angular Momentum for the Sun-Jupiter System")
    plt.show()
    
main()
    


