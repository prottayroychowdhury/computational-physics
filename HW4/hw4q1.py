import pickle
import numpy as np
import matplotlib.pyplot as plt


with open('ps04.pkl', 'rb') as file:
    xs, ys = pickle.load(file)
    
def find_max():
    curr_i = 0
    curr_max = ys[0]
    length = np.size(xs)
    for i in range(0, length):
        if ys[i] >= curr_max:
            curr_i, curr_max = i, ys[i]
    print(xs[curr_i], ys[curr_i])
    return curr_i, xs[curr_i], ys[curr_i]

def fit_parabola():
    max_i = find_max()[0]
    X, Y = np.zeros(3), np.zeros(3)
    i = 0
    for j in range(max_i - 1, max_i + 2):
        X[i], Y[i] = xs[j], ys[j]
        i += 1
    LN_Y = np.log(Y)
    return np.polyfit(X, LN_Y, 2)

def plot():
    X = np.linspace(0,27,1000)
    a, b, c = fit_parabola()
    Y = np.exp(a * X**2 + b * X + c)
    plt.figure(figsize = (8,5))
    plt.scatter(xs,ys, color = 'black', label = 'datapoints')
    plt.plot(X,Y, label = 'fitted curve')
    plt.axvline(-b/(2*a), color = 'red', linestyle = '--', label = 'maximum')
    plt.xlabel('x')
    plt.ylabel('y')
    plt.title("Gaussian approximation about the center of the given data")
    plt.legend()
    plt.show()
    
plot()
