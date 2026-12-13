import numpy as np

A = np.array([[0,1,2,2,1],[1,0,0,2,3],[2,0,3,4,0],[2,2,4,3,2],[1,3,0,2,0]])

def leading_eigenvalue(M):
    x = np.random.rand(5)
    x_hat = 1/np.linalg.norm(x) * x
    y = M @ x_hat
    y_hat = 1/np.linalg.norm(y) * y
    lamb = 0
    while np.abs(np.linalg.norm(y)-lamb) > 1e-7:
        lamb = np.linalg.norm(y)
        x_hat, y = y_hat, M @ y_hat
        y_hat = 1/np.linalg.norm(y) * y
    lamb = lamb if np.dot(x_hat, y_hat) > 0 else -1 * lamb
    return y_hat, lamb

def extreme_eigenvalues(M):
    v1, lamb1 = leading_eigenvalue(M)
    N = M - lamb1 * np.eye(M.shape[0])
    v2, lamb2 = leading_eigenvalue(N)
    return np.array([lamb1, lamb2+lamb1]), v1, v2

def smallest_magnitude_eigenvalue(M):
    x = np.random.rand(5)
    x_hat = 1/np.linalg.norm(x) * x
    y = np.linalg.solve(M,x_hat)
    y_hat = 1/np.linalg.norm(y) * y
    lamb = 0
    while np.abs(1/np.linalg.norm(y)-lamb) > 1e-7:
        lamb = 1/np.linalg.norm(y)
        x_hat, y = y_hat, np.linalg.solve(M,y_hat)
        y_hat = 1/np.linalg.norm(y) * y
    lamb = lamb if np.dot(x_hat, y_hat) > 0 else -1 * lamb
    return lamb

def nearest_eigenvalue(M, mu):
    N = M - mu * np.eye(M.shape[0])
    mineig = smallest_magnitude_eigenvalue(N)
    return mineig + mu

print(leading_eigenvalue(A))
print(extreme_eigenvalues(A))
print(smallest_magnitude_eigenvalue(A))
print(nearest_eigenvalue(A,4))


'''Output:
>>> %Run hw4q3.py
(array([0.33028906, 0.27525164, 0.55047969, 0.66057813, 0.27523502]), np.float64(8.99999994991141))
(array([ 8.99999994, -2.9999994 ]), array([0.33028914, 0.27523788, 0.55047697, 0.66057828, 0.27525377]), array([-1.99876520e-04,  7.07306503e-01,  3.99754565e-04, -3.99754947e-04,
       -7.06906749e-01]))
-1.0000001024136724
5.000000004196438'''