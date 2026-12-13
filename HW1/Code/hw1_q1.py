import numpy as np

def smallest_float():
    guess = 0.00000000000001
    while (1.0 + guess) > 1.0:
        guess /= 10.0
    guess *= 10.0
    return guess

def largest_float():
    return 1/smallest_float()

def largest_neg_exp():
    small = 745
    large = 746
    mid = (small + large)/2
    while np.exp(-1*small) != 0.0 and np.exp(-1*large) == 0:
        if np.exp(-1*mid) == 0.0:
            large = mid
        else:
            small = mid
        newmid = (small + large)/2.0
        if newmid == mid:
            if np.exp(-1*mid) != 0.0: return mid
            else: return small   
        mid = newmid
        
def largest_pos_exp():
    small = 709
    large = 710
    mid = (small + large)/2
    while np.exp(small) != np.inf and np.exp(large) == np.inf:
        if np.exp(mid) == np.inf:
            large = mid
        else:
            small = mid
        newmid = (small + large)/2.0
        if newmid == mid:
            if np.exp(mid) != np.inf: return mid
            else: return small   
        mid = newmid
 
def main():
    print(smallest_float()) #1e-15 (float, not double)
    print(largest_float()) #999999999999999.9
    print(largest_neg_exp()) #745.1332191019411
    print(largest_pos_exp()) #709.782712893384
    print(np.exp(-1*largest_neg_exp())) #5e-324
    print(np.exp(largest_pos_exp())) #1.7976931348622732e+308

main()
