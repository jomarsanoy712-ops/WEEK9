

#ErEo(A/d)
def get_capacitance_by_material(Permeability, Area, Distance):
    dielectronCon = 8.854 * 10e-12 #F/m
    capacitance = (Permeability * dielectronCon * Area) / Distance
    print(f"Capacitance of Material is {capacitance}")
    return capacitance

def get_capacitance_by_CV(Charge, Voltage):
    Capacitance = Charge / Voltage
    print(f"Capacitance by CV: {Capacitance} Farad")
    return Capacitance

# i = C dv/dt
def get_capacitance_current(capacitance, dvoverdt):
    ic = capacitance * dvoverdt
    print(f"Capacitor Current: {ic}")
    return ic

if __name__ == "__main__":
    get_capacitance_by_CV( Charge= 10, Voltage=0.5)