import numpy as np

V_plus = 5
R1 = 1e3
R2 = 4e3
R3 = 3e3
R4 = 2e3
I0 = 3e-9
VT = 0.05

def diode_voltage(V1, V2):
    return I0 * (np.exp((V1-V2)/VT) - 1)

def F(V):
    V1, V2 = V[0], V[1]
    diode_V = I0 * (np.exp((V1-V2)/VT) - 1)
    f1 = (V1 - V_plus)/R1 + V1/R3 + diode_V
    f2 = (V2 - V_plus)/R2 + V2/R4 - diode_V
    return np.array([f1, f2])

def J(V):
    V1, V2 = V[0], V[1]
    diode_term = I0/VT * np.exp((V1-V2)/VT)
    J11 = 1/R1 + 1/R3 + diode_term
    J12 = -1*diode_term
    J21 = -1*diode_term
    J22 = 1/R2 + 1/R4 + diode_term
    return np.array([[J11, J12],[J21, J22]])

def solve_system():
    V_guess = np.array([VT/2, VT/2])
    del_V = np.linalg.solve(J(V_guess), F(V_guess))
    while np.linalg.norm(F(V_guess)) > 1e-5:
        V_guess = V_guess - del_V
        del_V = np.linalg.solve(J(V_guess), F(V_guess))
    return V_guess

def main():
    Voltages = solve_system()
    V1, V2 = Voltages[0], Voltages[1]
    diode_V = diode_voltage(V1, V2)
    print(Voltages)
    print(V1-V2)
    
main()

#Output: [3.22256918 2.60432145] 0.6182477321478448
