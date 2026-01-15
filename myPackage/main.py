from resistor import resistor
from capacitor import capacitor
from inductor import inductor


while True:
    selector = input("Please select calculator: ")

    match selector.upper():
        case "CC_CV":
            print("Capacitance Calculator")

            charge = float(input("Please enter charge: "))
            voltage = float(input("Please enter voltage: "))

            capacitor.get_capacitance_by_CV(charge, voltage)

        case "R_OHM":
            print("Resistance OHM'S LAW")

            current = float(input("Please enter current: "))
            voltage = float(input("Please enter voltage: "))

            resistor.get_resistance_by_ohms_law(current, voltage)

        case "L_REACT":
            print("Inductive Reactance Calculator")
            frequency = float(input("Please enter frequency (Hz): "))
            inductance = float(input("Please enter inductance: "))

            inductor.get_inductive_reactance(frequency, inductance)


