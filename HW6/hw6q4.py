import numpy as np
import math

N = 10_000
k = np.arange(N // 2 + 1)
z = np.exp(2j * np.pi * k / N)

values = np.exp(2 * z)
coefficients = np.fft.irfft(np.conjugate(values), n=N)

for m in range(1, 21):
    estimate = math.factorial(m) * coefficients[m]
    print(f"m={m:2d}: estimate={estimate:.8g}, exact={2**m}")
    
    
'''m= 1: estimate=2, exact=2
m= 2: estimate=4, exact=4
m= 3: estimate=8, exact=8
m= 4: estimate=16, exact=16
m= 5: estimate=32, exact=32
m= 6: estimate=64, exact=64
m= 7: estimate=128, exact=128
m= 8: estimate=256, exact=256
m= 9: estimate=512, exact=512
m=10: estimate=1024, exact=1024
m=11: estimate=2048, exact=2048
m=12: estimate=4096, exact=4096
m=13: estimate=8192, exact=8192
m=14: estimate=16384, exact=16384
m=15: estimate=32768, exact=32768
m=16: estimate=65536, exact=65536
m=17: estimate=131072, exact=131072
m=18: estimate=262143.9, exact=262144
m=19: estimate=524287.39, exact=524288
m=20: estimate=1048613.8, exact=1048576'''