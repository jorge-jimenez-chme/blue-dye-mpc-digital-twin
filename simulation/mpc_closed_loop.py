import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

from model.parameters import params
from model.cstr_dyenamics import cstr_ode
from control.mpc_controller import build_mpc

def dutyd_func(t):
    return dutyd

def dutyw_func(t):
    return  params["dutyw"] if t < params["t_dutyw_step"] else params["dutyw_step"]

C_sp = params["C_sp"]
dt = params["dt"]
t_final = params["t"]
N = int(t_final/dt)

# Near nominal equilibrium
x0 = params['C0']
dutyd = params['dutyd']

x = np.array([x0])
u = np.array([dutyd])

mpc, mpc_model = build_mpc(params, C_sp=C_sp)
mpc.x0 = x
mpc.u0 = u
mpc.set_initial_guess()

# Logs
t_log = [0.0]
x_log = [x.copy()]
dutyd_log = []
dutyw_log = [dutyw_func(0.0)]

for i in range(N):
    t0 = i * dt
    t1 = (i + 1) * dt

    mpc.x0 = x

    u = mpc.make_step(x)
    dutyd = u.item()
    
    # Solve ODE System
    sol = solve_ivp(
        fun=lambda t, xx: cstr_ode(t, xx, params, dutyd_func=dutyd_func, dutyw_func=dutyw_func),
        t_span = (t0, t1),
        y0=x,
        method="BDF",
        rtol = 1e-8,
        atol=1e-10
    )

    x = sol.y[:, -1]

    t_log.append(t1)
    x_log.append(x.copy())
    dutyd_log.append(dutyd)
    dutyw_log.append(dutyw_func(t1))

t = np.array(t_log)
x_arr = np.array(x_log)
C = x_arr[:, 0]
dutyd_arr = np.array([dutyd_log[0]] + dutyd_log)
dutyw_arr = np.array(dutyw_log)

mpc_plotting = {
    "t":t,
    "C":C,
    "dutyd_arr":dutyd_arr,
    "dutyw_arr":dutyw_arr
}

# # Plots
# plt.figure()
# plt.plot(t, C, label="Tank Concentration")
# plt.xlabel("Time (min)")
# plt.ylabel("Concentration)")
# plt.title("Closed-Loop MPC: Concentration Response Measured Disturbance")
# plt.legend()
# plt.grid()
# plt.savefig("plots/mpc_C.png")

# plt.figure()
# plt.plot(t, dutyd_arr, label="Feed Dye Pump Duty")
# plt.plot(t, dutyw_arr, label="Feed Water Pump Duty")
# plt.xlabel("Time (min)")
# plt.ylabel("Pump Duty")
# plt.title("Closed-loop MPC: Manipulated Variable Measured Disturbance")
# plt.legend()
# plt.grid()
# plt.savefig("plots/mpc_dutyd.png")

# plt.show()