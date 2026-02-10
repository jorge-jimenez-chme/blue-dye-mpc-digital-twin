import do_mpc
import numpy as np
from model.cstr_mpc_model import build_dye_cstr_model

def build_mpc(params, C_sp):
    model = build_dye_cstr_model(params)
    mpc = do_mpc.controller.MPC(model)

    setup_mpc = {
        'n_horizon': params["n_horizon"],
        't_step': params["dt"],
        'store_full_solution': True
    }

    mpc.set_param(**setup_mpc)

    C = model.x['C']
    dutyd = model.u['dutyd']

    C_scale = 5
    dutyd_scale = 3

    mterm = ((C - C_sp)/C_scale)**2
    lterm = ((C - C_sp)/C_scale)**2

    mpc.set_objective(mterm=mterm, lterm=lterm)
    mpc.set_rterm(dutyd=1.0/(dutyd_scale**2))

    # Reactor Concentration Safety constraint
    if "C_min" in params:
        mpc.bounds['lower', '_x', 'C'] = params["C_min"]

    # Pump Duty Bounds
    dutyd_min = 0.0 
    dutyd_max = 1.0 
    mpc.bounds['lower', '_u', 'dutyd'] = dutyd_min
    mpc.bounds['upper', '_u', 'dutyd'] = dutyd_max

    p_template = mpc.get_p_template(1)

    def p_fun(t_now):

        dutyw_val = params["dutyw"]

        if t_now >= params["t_dutyw_step"]:
            dutyw_val = params["dutyw_step"]
    
        p_template['_p',0, 'dutyw',0] = dutyw_val

        return p_template

    mpc.set_p_fun(p_fun)

    mpc.setup()
    return mpc, model





