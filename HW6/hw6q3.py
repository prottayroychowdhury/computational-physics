import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

data = np.loadtxt("sunspots.txt")
months = data[:, 0]
spots = data[:, 1]
N = len(spots)

plt.figure()
plt.plot(months, spots)
plt.xlabel("Month since January 1749")
plt.ylabel("Sunspot number")
plt.title("Monthly sunspots")
plt.show()

power = np.abs(np.fft.rfft(spots))**2
k = np.arange(len(power))

plt.figure()
plt.plot(k, power)
plt.xlabel("Frequency bin k")
plt.ylabel(r"Power $|c_k|^2$")
plt.xlim(0, 100)
plt.show()

peak_k = np.argmax(power[1:]) + 1 
period_months = N / peak_k
print("Peak k:", peak_k)
print("Period in months:", period_months)
print("Period in years:", period_months / 12)

filename = "signal.txt" if Path("signal.txt").exists() else "pitch.txt"
signal = np.asarray(np.loadtxt(filename)).ravel()

signal_power = np.abs(np.fft.rfft(signal))**2
signal_k = np.argmax(signal_power[1:]) + 1
sample_rate = 10_000  # Hz
frequency = signal_k * sample_rate / len(signal)

plt.figure()
plt.plot(signal)
plt.xlabel("Sample")
plt.ylabel("Signal")
plt.title(f"Signal from {filename}")
plt.show()

plt.figure()
plt.plot(np.arange(len(signal_power)), signal_power)
plt.xlabel("Frequency bin k")
plt.ylabel(r"Power $|c_k|^2$")
plt.xlim(0, 100)
plt.show()

print("Signal peak k:", signal_k)
print("Buried signal frequency (Hz):", frequency)

y = np.loadtxt("pitch.txt")
N = len(y)
fs = 10000 

c = np.fft.rfft(y)
power = np.abs(c)**2

k_peak = np.argmax(power[1:]) + 1
frequency = k_peak * fs / N

print(k_peak)
print(frequency)