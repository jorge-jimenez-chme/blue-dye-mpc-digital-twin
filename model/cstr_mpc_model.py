import do_mpc
import casadi as ca
from model.cstr_dyenamics import get_Flowrate

def build_dye_cstr_model(params):
    model_type = 'continuous'
    model = do_mpc.model.Model(model_type)

    C = model.set_variable(var_type='_x', var_name='C')
    dutyd = model.set_variable(var_type='_u', var_name='dutyd')
    dutyw = model.set_variable(var_type='_p', var_name='dutyw')
    
    Fw_max = params["Fw_max"]
    V = params["V"]
    Fd_max = params["Fd_max"]
    Cd = params["Cd"]

    Fw = get_Flowrate(Fw_max, dutyw)
    Fd = get_Flowrate(Fd_max, dutyd)

    dC = (Fd / V) * (Cd - C) - (Fw / V) * C

    model.set_rhs('C', dC)
    model.setup()

    return model