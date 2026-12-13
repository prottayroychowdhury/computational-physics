import numpy as np

def not_smallest_float(x):
    return 1. + np.exp(x) > 1.

def find_root(f, x1, x2):
    print(f(x1),f(x2))
    if f(x1) and not f(x2):
        xtrue, xfalse = x1, x2
    elif f(x2) and not f(x1):
        xtrue, xfalse = x2, x1
    else:
        raise Exception("Invalid (x1,x2)")
    
    xmid = (xtrue + xfalse)/2
    while xmid != xtrue:
        if f(xmid):
            xtrue = xmid
        else:
            xfalse = xmid
        xmid = (xtrue + xfalse)/2
        print(xtrue, xfalse, xmid)
    return (xmid, f(xmid), np.exp(xmid))

print(find_root(not_smallest_float, -0, -50)) #The answer is 1.1102230246251573e-16, different from 1e-15 in PSET1 