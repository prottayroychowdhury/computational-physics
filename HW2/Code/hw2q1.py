import numpy as np

data = np.loadtxt('ps02.csv') #All ones, 30000100 entries
size = np.size(data) 

sum1 = np.sum(data)
print(sum1)

data2 = np.flip(data)
sum2 = np.sum(data2)
print(sum2)

sum3 = 0
i=0
j = 1001
while j <= 30000101:
    sum_curr = np.sum(data[i:j])
    sum3 += sum_curr
    i, j = j, j+1000
print(sum3)

array1 = np.ones_like(data) #Getting the true sum
if data.all() == array1.all():
    data = array1
print(np.sum(data))

    