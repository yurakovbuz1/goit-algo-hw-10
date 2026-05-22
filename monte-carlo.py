import matplotlib.pyplot as plt
import scipy.integrate as spi
import numpy as np
import random

# Визначення функції та межі інтегрування
def f(x):
    return x ** 2

def is_inside(x, y):
    return y <= f(x)

a = 0  # Нижня межа
b = 2  # Верхня межа

# Створення діапазону значень для x
x = np.linspace(-0.5, 2.5, 400)
y = f(x)
y_max = f(b)

points = [(random.uniform(a, b), random.uniform(0, y_max)) for _ in range(15000)]
inside_points = [point for point in points if is_inside(point[0], point[1])]

# Кількість усіх точок та точок всередині
N = len(points)
M = len(inside_points)

S, error = spi.quad(f, a, b)  # Теоретична площа
Sm = (M / N) * (a * b) 
Sm = (M / N) * ((b - a) * y_max)

print(f"Кількість точок всередині трикутника: {M}, загальна кількість точок: {N}")
print(f"Теоретична площа трикутника: {S}, площа за методом Монте-Карло: {Sm}")

# Створення графіка
fig, ax = plt.subplots()

# Малювання функції
ax.plot(x, y, 'r', linewidth=2)

# Заповнення області під кривою
ix = np.linspace(a, b)
iy = f(ix)
ax.fill_between(ix, iy, color='gray', alpha=0.3)

# Налаштування графіка
ax.set_xlim([x[0], x[-1]])
ax.set_ylim([0, max(y) + 0.1])
ax.set_xlabel('x')
ax.set_ylabel('f(x)')

# Додавання меж інтегрування та назви графіка
ax.axvline(x=a, color='gray', linestyle='--')
ax.axvline(x=b, color='gray', linestyle='--')
ax.set_title('Графік інтегрування f(x) = x^2 від ' + str(a) + ' до ' + str(b))
plt.grid()
plt.show()
