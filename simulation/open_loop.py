import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

from model.parameters import params
from model.cstr_dyenamics import cstr_ode
from model.cstr_dyenamics import get_conc

def dutyd_func(t):
    return params["dutyd"] if t < params["t_dutyd_step"] else params["dutyd_step"]

def dutyw_func(t):
    return  params["dutyw"] if t < params["t_dutyw_step"] else params["dutyw_step"]

# Initial Conditions
x0 = [params["C0"]]

# Time span (min)
t_span = (0, params["t"])
t_eval = np.arange(0, params["t"], params["dt"])

# Solve ODE System
sol = solve_ivp(
    fun=lambda t, x: cstr_ode(t, x, params, dutyd_func=dutyd_func, dutyw_func=dutyw_func),
    t_span = t_span,
    y0=x0,
    t_eval = t_eval,
    method="BDF",
    rtol = 1e-8,
    atol=1e-10
)

# Results
t = sol.t
C = sol.y[0]

dutyd = [dutyd_func(tt) for tt in t]
dutyw = [dutyw_func(tt) for tt in t]

open_loop_plotting = {
    "t":t,
    "C":C,
    "dutyd":dutyd,
    "dutyw":dutyw
}

# # Plots
# plt.figure()
# plt.plot(t, C, label="Reactor Concentration")
# plt.xlabel("Time (min)")
# plt.ylabel("C")
# plt.title("Open-Loop CSTR Concentration")
# plt.legend()
# plt.grid()
# plt.savefig("plots/open_loop_C.png")

# plt.figure()
# plt.plot(t, dutyd, label="Feed Dye Pump Duty Cycle")
# plt.plot(t, dutyw, label="Feed Water Pump Duty Cycle")
# plt.xlabel("Time (min)")
# plt.ylabel("Duty Cycle")
# plt.title("Duty Cycle of Feed Pumps")
# plt.legend()
# plt.grid()
# plt.savefig("plots/open_loop_duty.png")

# plt.show()