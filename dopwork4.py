import numpy as np
import matplotlib.pyplot as plt

pi = np.pi

def f(x):
    return np.where(x < 1, np.exp(x) - 3, np.sin(2 * x))

def a0():
    x = np.linspace(-pi, pi, 20000)
    return (1 / pi) * np.trapz(f(x), x)

def an(n):
    x = np.linspace(-pi, pi, 20000)
    return (1 / pi) * np.trapz(f(x) * np.cos(n * x), x)

def bn(n):
    x = np.linspace(-pi, pi, 20000)
    return (1 / pi) * np.trapz(f(x) * np.sin(n * x), x)

def S(x, N):
    s = a0() / 2
    for n in range(1, N + 1):
        s += an(n) * np.cos(n * x) + bn(n) * np.sin(n * x)
    return s

x = np.linspace(-pi, pi, 4000)

plt.figure(figsize=(10, 6))
plt.plot(x, f(x), 'k', linewidth=2.5, label='f(x)')
plt.plot(x, S(x, 5), 'orange', linewidth=2, label='S5(x)')
plt.plot(x, S(x, 100), 'green', linewidth=1.8, label='S100(x)')

plt.xlim(-pi, pi)
plt.grid(True)
plt.legend()
plt.show()
