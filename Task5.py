import numpy as np
import matplotlib.pyplot as plt

# Параметры (вариант 1, группа 825, n=3)
m = 1326.0
mu = 1400.0
k1 = 12360.0
alpha = np.radians(30)
U = 2.5
F0 = 6000.0
g = 9.8
gamma = 0.15
vx0 = 1.8
vy0 = 0.0

# Константы уравнений
Gx = -m * g * np.sin(alpha)
Gy = -m * g * np.cos(alpha)
Ux = U * np.cos(alpha)
Uy = -U * np.sin(alpha)

ax_const = (F0 + Gx) / m + mu * Ux / m
bx = mu / m
ay_const = Gy / m + mu * Uy / m
by = mu / m
ky = k1 / m

# Установившиеся значения
vx_star = ax_const / bx
y_star = -ay_const / ky
x0 = 0.0
y0 = gamma * y_star

# Система ОДУ
def deriv(state, t):
    x, y, vx, vy = state
    dvx = -bx * vx + ax_const
    dvy = -ky * y - by * vy + ay_const
    return np.array([vx, vy, dvx, dvy])

# Параметры интегрирования
tau = 2.09            # интервал, с
dt = tau / 1200
N = int(tau / dt) + 1
t = np.linspace(0, tau, N)
state0 = np.array([x0, y0, vx0, vy0])

# Метод Рунге-Кутты 4
def rk4(deriv, state0, t):
    sol = np.zeros((len(t), len(state0)))
    sol[0] = state0
    for i in range(1, len(t)):
        dt_ = t[i] - t[i-1]
        s = sol[i-1]
        k1 = deriv(s, t[i-1])
        k2 = deriv(s + 0.5*dt_*k1, t[i-1]+0.5*dt_)
        k3 = deriv(s + 0.5*dt_*k2, t[i-1]+0.5*dt_)
        k4 = deriv(s + dt_*k3, t[i-1]+dt_)
        sol[i] = s + dt_/6.0 * (k1 + 2*k2 + 2*k3 + k4)
    return sol

sol = rk4(deriv, state0, t)
x, y, vx, vy = sol[:,0], sol[:,1], sol[:,2], sol[:,3]

# Построение графиков
plt.figure(figsize=(10,8))
plt.subplot(2,2,1)
plt.plot(t, x, 'b')
plt.xlabel('t, c'); plt.ylabel('x, м'); plt.title('x(t)'); plt.grid(True)

plt.subplot(2,2,2)
plt.plot(t, y, 'r')
plt.xlabel('t, c'); plt.ylabel('y, м'); plt.title('y(t)'); plt.grid(True)

plt.subplot(2,2,3)
plt.plot(t, vx, 'g')
plt.xlabel('t, c'); plt.ylabel('v_x, м/с'); plt.title('v_x(t)'); plt.grid(True)

plt.subplot(2,2,4)
plt.plot(t, vy, 'm')
plt.xlabel('t, c'); plt.ylabel('v_y, м/с'); plt.title('v_y(t)'); plt.grid(True)

plt.tight_layout()
plt.savefig('P5_var1_825_n3.png')
plt.show()

# Фазовая траектория
plt.figure()
plt.plot(x, y, 'k')
plt.xlabel('x, м'); plt.ylabel('y, м'); plt.title('Траектория y(x)')
plt.grid(True)
plt.savefig('P5_var1_825_n3_traj.png')
plt.show()

# Вывод характеристик
print(f"Установившаяся скорость vx* = {vx_star:.3f} м/с")
print(f"Установившееся положение y* = {y_star:.3f} м")
print(f"Постоянная времени по x: T_x = {m/mu:.3f} с")
omega = np.sqrt(k1/m - (mu/(2*m))**2)
print(f"Период колебаний по y: T_osc = {2*np.pi/omega:.3f} с")