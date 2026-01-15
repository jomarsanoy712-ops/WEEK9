import math

def get_inductor_value_of_material(relativeP, permeability, turns, area, length):
    inductance = (relativeP * permeability * turns * turns * area) / length
    print(f"inductor value: {inductance}")
    return inductance

#XL
def get_inductive_reactance(frequency, inductance):
    reactance = 2 * math.pi * frequency * inductance
    print(f"inductive reactance is: " , str(reactance) + "ohms")
    return reactance

# VL = L di/dt
# Ic = C dv/dt

if __name__ == "__main__":
    get_inductive_reactance(1000, 0.00029)