
import numpy as np
import matplotlib.pyplot as plt

r = 1.0                         # circle radius

p = np.array([0.5,  0.7])       # initial position (x, y)
v = np.array([1.0, -0.2])       # initial velocity (vx, vy)


T = 20.                         # total simulation time


path_x = [p[0]]
path_y = [p[1]]

t_rem = T

plt.axes(aspect='equal')
alpha = np.linspace(0, 2 * np.pi, 1000)
x_circle = r * np.cos(alpha)
y_circle = r * np.sin(alpha)
plt.plot(x_circle, y_circle, 'r-')

while t_rem > 0:
    a = np.dot(v, v)
    b = np.dot(p, v) * 2
    c = np.dot(p, p) - r ** 2
    discriminant = b ** 2 - 4 * a * c
    t_col = (-b + discriminant ** 0.5) / (2 * a)
    if t_col > t_rem:
        p += v * t_rem
        path_x.append(p[0])
        path_y.append(p[1])
        break
    else:
        p += v * t_col
        path_x.append(p[0])
        path_y.append(p[1])
        t_rem -= t_col
        norm = p
        v -= 2 * np.dot(v, norm) * norm

plt.plot(path_x, path_y, 'b--')
plt.plot(path_x[0], path_y[0], 'ko')
plt.plot(path_x[-1], path_y[-1], 'g>')
plt.show()
