import numpy as np
import matplotlib.pyplot as plt

R = np.arange(2.5, 4.0, 0.001)
points = np.zeros((1500*100, 2))

i=0
x_curr = 0.5
r_curr = 0

while i < 1500*1100:
    if i % 1100 == 0:
        r_curr = R[i//1100]
        x_curr = 0.5
    elif (i % 1100) < 1000:
        x_curr = r_curr * x_curr * (1-x_curr)
    else:
        index = (i//1100)*100 + (i%1100)-1000
        x_curr = r_curr * x_curr * (1-x_curr)
        points[index,0], points[index,1] = r_curr, x_curr
    i += 1
    
plt.scatter(points[:,0], points[:,1], color = 'black', s = 0.1, alpha = 0.5)
plt.xlim(2.5,4)
plt.xlabel('r'); plt.ylabel('x'), plt.title('The logistic map')
plt.show()
    
    
         
    
    

        
        