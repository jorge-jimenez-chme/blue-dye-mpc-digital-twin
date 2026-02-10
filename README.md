# Blue Dye Mixing Tank – Nonlinear MPC Digital Twin

This project implements a nonlinear dynamic model and Model Predictive Control (MPC)
framework for a dye–water continuous stirred-tank mixing process.

The goal is to regulate tank concentration under disturbances in feed flow
while respecting actuator and safety constraints.

---

## Features

- First-principles nonlinear mass balance model
- PI vs MPC comparison
- Actuator constraints (pump duty cycle bounds)
- Measured disturbance feedforward (water flow step)
- Safety constraints on minimum concentration
- Built using CasADi and do-mpc

---

## Model

State variable:

- C: dye concentration in the mixing tank

Manipulated variable:

- u_d: dye pump duty cycle

Disturbance:

- u_w: water pump duty cycle (step increase)

Dynamics:

dC/dt = (Fd/V)*(Cd - C) - (Fw/V)*C

## Results

### MPC Concentration Tracking

![MPC Concentration](plots/comparison_plot.png)

### Pump Duty Response

![Pump Duty](plots/mpc_dutyd.png)

---

## How to Run

Install dependencies:

```bash
pip install -r requirements.txt
