import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider, RadioButtons

# === Celecocorn fractal function ===
def celecocorn(z, c, power, func1, func2):
    # Apply Function 1 to z ** power
    z_pow = z ** power
    f1 = apply_function(func1, z_pow)
    f2 = apply_function(func2, z_pow)
    return f1 * f2 + c

# === Apply selected function ===
def apply_function(name, z):
    if name == 'sin':
        return np.sin(z)
    elif name == 'cos':
        return np.cos(z)
    elif name == 'tan':
        return np.tan(z)
    elif name == 'abs':
        return np.abs(z)
    elif name == 'sqrt':
        return np.sqrt(z)
    elif name == 'rabs':
        return np.abs(z.real) + 1j * z.imag
    elif name == 'conj':
        return np.conj(z)
    else:
        return z

# === Parameters ===
width, height = 800, 800
x_min, x_max = -2.0, 2.0
y_min, y_max = -2.0, 2.0
max_iter = 50

x = np.linspace(x_min, x_max, width)
y = np.linspace(y_min, y_max, height)
X, Y = np.meshgrid(x, y)
C = X + 1j * Y

# === Rendering function ===
def render(power, func1, func2):
    Z = np.zeros_like(C)
    M = np.full(C.shape, True)
    result = np.zeros(C.shape)
    for i in range(max_iter):
        Z[M] = celecocorn(Z[M], C[M], power, func1, func2)
        M_new = np.abs(Z) < 4
        result += M & M_new
        M = M_new
    return result

# === Initial values ===
power_init = 2
func1_init = 'rabs'
func2_init = 'conj'

# === Initial render ===
data = render(power_init, func1_init, func2_init)

# === Plot setup ===
fig, ax = plt.subplots(figsize=(7,7))
plt.subplots_adjust(left=0.25, bottom=0.25)
img = ax.imshow(data, extent=(x_min, x_max, y_min, y_max),
                cmap='magma', origin='lower')
ax.set_title(f"Celecocorn Fractal (Function 1: {func1_init}, Function 2: {func2_init})")
ax.set_xlabel("Re(c)")
ax.set_ylabel("Im(c)")

# === Slider setup ===
ax_slider = plt.axes([0.25, 0.1, 0.5, 0.03])
slider = Slider(ax_slider, 'Power', 1, 6, valinit=power_init, valstep=0.1)

# === Function selection dropdowns (radio buttons) ===
options = ['sin', 'cos', 'tan', 'abs', 'sqrt', 'rabs', 'conj']

# Function 1
ax_func1 = plt.axes([0.05, 0.4, 0.15, 0.25])
radio_func1 = RadioButtons(ax_func1, options, active=options.index(func1_init))
ax_func1.set_title("Function 1", fontsize=10)

# Function 2
ax_func2 = plt.axes([0.85, 0.4, 0.15, 0.25])
radio_func2 = RadioButtons(ax_func2, options, active=options.index(func2_init))
ax_func2.set_title("Function 2", fontsize=10)

# === Update handler ===
def update(val):
    p = slider.val
    f1 = radio_func1.value_selected
    f2 = radio_func2.value_selected
    img.set_data(render(p, f1, f2))
    ax.set_title(f"Celecocorn Fractal (Function 1: {f1}, Function 2: {f2})")
    fig.canvas.draw_idle()

slider.on_changed(update)
radio_func1.on_clicked(update)
radio_func2.on_clicked(update)

plt.show()