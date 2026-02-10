import numpy as np

# This file holds the physical parameters for the Blue Dye CSTR Project

params = {
    
    "Fw_max":100.0, # Feed Water Max Flow Rate (mL/min)
    "dutyw":0.4, # Feet Water Duty Cycle
    "V":1000.0, # Reactor volume (mL)
    "Fd_max":100.0 , # Feed Dye Max Flow Rate (mL/min)
    "dutyd": 0.3, # Feed Dye Duty Cycle

    # Disturbance parameters
    "dutyw_step":0.7, # Feed water step input
    "t_dutyw_step":50, # Feed water step time

    "dutyd_step":0.3, # Feed dye step input
    "t_dutyd_step":1000000, # Feed dye step time: not used at this time

    "Cd":0.8, # Feed concentration
    "C0":0.4, # Inital tank concentration
    "C_sp":0.3, # Setpoint tank concentration
    "C_min":0.1, # Minimum tank concentration safety limit, the water molecules, when placed in this tank, have been identified to spontaneously fuse and release immense amounts of energy, endangering the world.

    "dt": 0.5, # Time steps
    "t":100.0, # Total Time
    "n_horizon":80 # MPC Horizon

}