import pickle
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import minimize

def predict(pars, xs):
    beta, alpha, mu = pars[0], pars[1], pars[2]
    ys = beta + alpha * np.exp(-0.5*(xs - mu)**2)
    return ys

def loss(pars, xs, ys):
    prediction = predict(pars, xs)
    error = (prediction - ys) ** 2
    return np.sum(error)

def optimize(xs, ys):
    result = minimize(loss, x0=np.array([1, 0.9, 13]), args=(xs, ys))
    return result.x
    
def main():
    with open('ps04.pkl', 'rb') as file:
        xs, ys = pickle.load(file)
    
    xplot = np.linspace(0, 20, 200) 
    pars = np.array([1, 0.9, 13])
    print(loss(pars, xs, ys))
    
    plt.figure()
    plt.scatter(xs, ys, color = 'black', marker = 's', label = 'data points')
    plt.plot(xplot, predict(pars, xplot), 'r--', label = 'prediction')
    plt.xlabel('x'); plt.ylabel('y'); plt.legend()
    plt.title('Initial prediction for the best-fit curve')
    plt.show()    
    plt.figure()
    
    best_pars = optimize(xs, ys)
    print(best_pars)
    print(loss(best_pars, xs, ys))
    plt.scatter(xs, ys, color = 'black', marker = 's', label = 'data points')
    plt.plot(xplot, predict(best_pars, xplot), 'r-', label = 'best-fit curve')
    plt.xlabel('x'); plt.ylabel('y'); plt.legend()
    plt.title('Least-squares curve for the given data')
    plt.show()
    
main()

'''Output: '''