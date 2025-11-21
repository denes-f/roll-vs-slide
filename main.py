import numpy as np
import matplotlib.pyplot as plt

# Physical constants
g = 9.81  # m/s^2

# Range Rover L460-like parameters (worst-case loaded)
t = 1.703      # average track width [m] (from ~1702–1704 mm)
h = 0.85       # assumed loaded CG height [m], worst case

# Rollover lateral acceleration [m/s^2]
a_roll = (t / (2 * h)) * g

# Friction coefficient range
mu = np.linspace(0.0, 1.5, 400)

# Sliding limit [m/s^2]
a_slide = mu * g

# Crossover mu* where sliding limit = rollover limit
mu_star = a_roll / g  # == t/(2h)

# Plot range for lateral acceleration
a_y_max = 1.5 * g  # upper axis limit (around 1.5 g)
a_y_min = 0.0

fig, ax = plt.subplots()

# Plot the limit lines
ax.plot(mu, a_slide, label=r"Sliding limit: $a_y = \mu g$")
ax.axhline(a_roll, linestyle="--",
           label=fr"Rollover limit: $a_y = {a_roll:.2f}\,\mathrm{{m/s^2}}$")

# Masks for where each mechanism is the FIRST to occur
sliding_first = a_slide <= a_roll   # mu <= mu_star
rolling_first = a_roll < a_slide    # mu > mu_star

# --- Shading regions ABOVE the limits (where failure occurs) ---

# 1) Sliding region: for mu where sliding happens before rollover
#    Shade from a_slide up to a_y_max
ax.fill_between(
    mu,
    a_slide,
    a_y_max,
    where=sliding_first,
    alpha=0.3,
    label="Region where sliding occurs first"
)

# 2) Rollover region: for mu where rollover happens before sliding
#    Shade from a_roll up to a_y_max
ax.fill_between(
    mu,
    a_roll,
    a_y_max,
    where=rolling_first,
    alpha=0.3,
    label="Region where rollover occurs first"
)

# Vertical line at mu*
ax.axvline(mu_star, linestyle=":",
           label=fr"$\mu^* = {mu_star:.2f}$")

# Axes labels and title
ax.set_xlabel(r"Friction coefficient $\mu$")
ax.set_ylabel(r"Lateral acceleration $a_y$ [m/s$^2$]")
ax.set_title("Roll vs. Slide Lateral Acceleration Limits\nRange Rover L460-like SUV (Worst-case Loaded)")

# Limits and grid
ax.set_ylim(a_y_min, a_y_max)
ax.set_xlim(mu[0], mu[-1])
ax.grid(True)

ax.legend(loc="best")
plt.tight_layout()
plt.show()