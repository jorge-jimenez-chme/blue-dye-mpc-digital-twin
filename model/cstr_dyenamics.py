import numpy as np

def get_conc(k, B, B0):
    """
    Docstring for get_conc
    
    :param k: constant obtained from Beer's law using dilution's and curve fitting
    :param B: light sensor reading of unknown concentration
    :param B0: light sensor reading of pure water
    """
    Conc = -(np.log(B / B0))/k
    return Conc

def get_Flowrate(F_max, duty):
    
    F = F_max * duty
    return F

def cstr_ode(t, x, p, dutyd_func=None, dutyw_func=None):

    Fw_max = p["Fw_max"]
    dutyw = dutyw_func(t) if dutyw_func is not None else p["dutyw"]
    V = p["V"]
    Cd = p["Cd"]
    Fd_max = p["Fd_max"]
    dutyd = dutyd_func(t) if dutyd_func is not None else p["dutyd"]

    Fd = get_Flowrate(Fd_max, dutyd)
    Fw = get_Flowrate(Fw_max, dutyw)

    C = x

    dC_dt = (Fd / V) * (Cd - C) - (Fw / V) * C

    return dC_dt

