import numpy as np
from model.parameters import params
import matplotlib.pyplot as plt

def dutyd_func(t):
    return params["dutyd"] if t < params["t_dutyd_step"] else params["dutyd_step"]

def dutyw_func(t):
    return  params["dutyw"] if t < params["t_dutyw_step"] else params["dutyw_step"]

def manipulated_variable(C_min, C, u_bias, Kp, e, Ki, I):
    if (C - C_min) / C_min <= 0.02:
        return 1.0, True
    else:
        u= u_bias + Kp*e + Ki*I
        u = np.clip(u, 0.0, 1.0)
        return u, False

dt = params["dt"]
t_final = params["t"]
t = np.arange(0, t_final + dt, dt)
N = len(t)

C = np.zeros(N)
u = np.zeros(N-1) # Dye duty cycle

C[0] = params["C0"]

C_sp = params["C_sp"]

Kp = 1.8
Ki = 1.4

u_bias = params["dutyd"]

I = 0.0
Fd_arr = np.zeros(N-1)
Fw_arr = np.zeros(N-1)

for k in range(N-1):
    e = C_sp - C[k]
    u[k], override = manipulated_variable(params["C_min"], C[k], u_bias, Kp, e, Ki, I)
    
    if not override:
        I += e * dt

    Fd_arr[k] = params["Fd_max"] * u[k]
    Fw_arr[k] = params["Fw_max"] * dutyw_func(t[k])

    dC_dt = (Fd_arr[k] / params["V"]) * (params["Cd"] - C[k]) - (Fw_arr[k] / params["V"]) * C[k]
    C[k+1] = C[k] + dC_dt * dt

Cmin_arr = params["C_min"] * np.ones_like(t)

PI_plotting = {
    "t":t,
    "C":C,
    "Cmin_arr":Cmin_arr,
    "u":u,
    "Fd_arr":Fd_arr,
    "Fw_arr":Fw_arr,
}

# plt.figure()
# plt.plot(t, C, label="Concentration of Tank")
# plt.plot(t, Cmin_arr, label="Minimum Concentration Limit")
# plt.xlabel("Time (min)")
# plt.ylabel("C")
# plt.title("PI Closed-Loop CSTR Concentration")
# plt.legend()
# plt.grid()
# plt.savefig("plots/PI_closed_loop_C.png")

# plt.figure()
# plt.plot(t[:-1], u, label="Feed dye pump duty cycle")
# plt.xlabel("Time (min)")
# plt.ylabel("C")
# plt.title("PI Closed-Loop CSTR Feed Dye Pump Duty Cycle")
# plt.legend()
# plt.grid()
# plt.savefig("plots/PI_closed_loop_duty.png")

# plt.figure()
# plt.plot(t[:-1], Fd_arr, label="Feed Dye Flow Rate")
# plt.plot(t[:-1], Fw_arr, label='Feed water flow rate')
# plt.xlabel("Time (min)")
# plt.ylabel("mL/min")
# plt.title("PI Closed-Loop CSTR Flows")
# plt.legend()
# plt.grid()
# plt.savefig("plots/PI_closed_loop_flows.png")
# plt.show()