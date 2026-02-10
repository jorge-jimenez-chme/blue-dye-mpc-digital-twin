import matplotlib.pyplot as plt
from simulation.mpc_closed_loop import mpc_plotting
from simulation.PI_closed_loop import PI_plotting
from simulation.open_loop import open_loop_plotting

# Open Loop Plots
plt.figure()
plt.plot(open_loop_plotting["t"], open_loop_plotting["C"], label="Open Loop")
plt.plot(PI_plotting["t"], PI_plotting["C"], label="PI Closed Loop")
plt.plot(mpc_plotting["t"], mpc_plotting["C"], label="MPC Closed Loop")
plt.xlabel("Time (min)")
plt.ylabel("C")
plt.title("Open-Loop, PI, and MPC CSTR Concentration")
plt.legend()
plt.grid()
plt.savefig("plots/comparison_plot.png")

plt.figure()
plt.plot(mpc_plotting["t"], mpc_plotting["dutyd_arr"], label="Feed Dye Pump Duty - MPC")
plt.plot(mpc_plotting["t"], mpc_plotting["dutyw_arr"], label="Feed Water Pump Duty", linestyle="--")
plt.plot(PI_plotting["t"][:-1], PI_plotting["u"], label="Feed Dye Pump Duty - PI")
plt.plot(open_loop_plotting["t"], open_loop_plotting["dutyd"], label="Feed Dye Pump Duty - Open Loop")
plt.xlabel("Time (min)")
plt.ylabel("Pummp Duty")
plt.title("Closed-loop MPC: Manipulated Variable Measured Disturbance")
plt.legend()
plt.grid()
plt.savefig("plots/mpc_dutyd.png")

plt.show()