def f(x):
    return x*(x-1)

def derivative(func, x1, tol):
    return (f(x1+h)-f(x1))/h

h_list = [1e-2, 1e-4, 1e-6, 1e-8, 1e-10, 1e-12, 1e-14]

print("Analytically, df/dx = 1")
for h in h_list:
    print(f"h = {h}, df/dx = {derivative(f, 1, h)}")
    