from re import match
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns

class DischargingFunction:
    def __init__(self, E, B):
        self.E = E
        self.B = B

    def evaluate(self, x):
        return self.E * np.exp(-x / self.B)

# Dischargin function with extra linear term for better fit
class DischargingFunctionWithLinear:
    def __init__(self, E, B, C):
        self.E = E
        self.B = B
        self.C = C

    def evaluate(self, x):
        return (1 + self.C * x) * ( self.E * np.exp(-x / self.B)) # Adding a linear term to the exponential for better fit
    
class ChargingFunction:
    def __init__(self, E, B):
        self.E = E
        self.B = B

    def evaluate(self, x):
        return 1 - self.E * np.exp(-x / self.B)
    
#Charing function with extra linear term for better fit
class ChargingFunctionWithLinear:
    def __init__(self, E, B, C):
        self.E = E
        self.B = B
        self.C = C

    def evaluate(self, x):
        return (1 + self.C * x) * (1 - self.E * np.exp(-x / self.B))  # Adding a linear term to the exponential for better fit

class FunctionPlotter:
    def __init__(self, functions_dict, graph_label='Exponential Functions'):
        self.functions_dict = functions_dict
        self.graph_label = graph_label

    def plot_functions(self):
        sns.set_theme(style="darkgrid")  # Apply Seaborn styling
        palette = sns.color_palette("Blues", len(self.functions_dict))  # Use a palette of blues
        x = np.linspace(0, 10, 500)  # Define the range of x values
        plt.figure(figsize=(10, 6))

        for i, (func_id, func) in enumerate(self.functions_dict.items()):
            y = func.evaluate(x)
            if func_id == 'Predicted':
                color = 'coral'  # Set 'Predicted' curve to coral
            else:
                color = palette[i % len(palette)]  # Cycle through the palette for other curves

            if isinstance(func_id, str):
                plt.plot(x, y, label=func_id, color=color)
            else:
                plt.plot(x, y, color=color)

        plt.xlabel('Time', color='teal')
        plt.ylabel('Voltage', color='teal')
        plt.title(self.graph_label, color='teal')
        plt.legend()
        plt.grid(True)
        plt.show()
        
class QuadFunctionPlotter:
    def __init__ (self, functions, graph_label='Capacitance Curves Comparison', graph_labels=None):
        self.functions = functions
        self.graph_label = graph_label
        self.graph_labels = graph_labels or ['First Discharge Curves', 'Second Discharge Curves', 'First Charging Curves', 'Second Charging Curves']
    def plot_functions(self):
        sns.set_theme(style="darkgrid")  # Apply Seaborn styling
        fig, axs = plt.subplots(2, 2, figsize=(15, 10))
        fig.suptitle(self.graph_label, color='teal', fontsize=16)

        for i, functions in enumerate(self.functions):
            row = i // 2
            col = i % 2
            plt.sca(axs[row][col])  # Set the current axis
            x = np.linspace(0, 10, 500)  # Define the range of x values
            palette = sns.color_palette("Blues", len(functions))  # Use a palette of blues
            for j, (func_id, func) in enumerate(functions.items()):
                y = func.evaluate(x)
                if func_id == 'Predicted':
                    color = 'coral'  # Set 'Predicted' curve to coral
                else:
                    color = palette[j % len(palette)]  # Cycle through the palette for other curves

                if isinstance(func_id, str):
                    plt.plot(x, y, label=func_id, color=color)
                else:
                    plt.plot(x, y, color=color)
            plt.xlabel('Time', color='teal')
            plt.ylabel('Voltage', color='teal')
            plt.title(self.graph_labels[i], color='teal')
            plt.legend()
            plt.grid(True)
        
        plt.tight_layout(rect=[0, 0.03, 1, 0.95])  # Adjust layout to make room for the main title
        plt.show()
        
functions_first_discharging = {
    '1': DischargingFunction(E=1, B=0.4785),
    '2': DischargingFunction(E=1, B=0.4792),
    '3': DischargingFunction(E=1, B=0.4771),
    '4': DischargingFunction(E=1, B=0.4819),
    '5': DischargingFunction(E=1, B=0.4821),
    'Predicted': DischargingFunction(E=1, B=0.47)
}

plotter_first_discharge = FunctionPlotter(functions_first_discharging, graph_label='Capacitance Discharging Curves (470kΩ)')



functions_second_discharging = {
    '1': DischargingFunction(E=1, B=0.7385),
    '2': DischargingFunction(E=1, B=0.743),
    '3': DischargingFunction(E=1, B=0.7501),
    '4': DischargingFunction(E=1, B=0.7523),
    '5': DischargingFunction(E=1, B=0.7457),
    'Predicted': DischargingFunction(E=1, B=0.82)
}

plotter_second_discharge = FunctionPlotter(functions_second_discharging, graph_label='Capacitance Discharging Curves (820kΩ)')



functions_second_discharging_corrected = {
    '1': DischargingFunctionWithLinear(E=1, B=0.7385, C=0.056),
    '2': DischargingFunctionWithLinear(E=1, B=0.743, C=0.056),
    '3': DischargingFunctionWithLinear(E=1, B=0.7501, C=0.056),
    '4': DischargingFunctionWithLinear(E=1, B=0.7523, C=0.056),
    '5': DischargingFunctionWithLinear(E=1, B=0.7457, C=0.056),
    'Predicted': DischargingFunction(E=1, B=0.82)
}

plotter_second_discharge_corrected = FunctionPlotter(functions_second_discharging_corrected, graph_label='Capacitance Discharging Curves with Linear Correction (820kΩ)')



functions_first_charging = {
    '1': ChargingFunction(E=1, B=0.4665),
    '2': ChargingFunction(E=1, B=0.4569),
    '3': ChargingFunction(E=1, B=0.4585),
    '4': ChargingFunction(E=1, B=0.454),
    '5': ChargingFunction(E=1, B=0.4609),
    'Predicted': ChargingFunction(E=1, B=0.47)
}

plotter_first_charging = FunctionPlotter(functions_first_charging, graph_label='Capacitance Charging Curves (470kΩ)')



functions_second_charging = {
    '1': ChargingFunction(E=1, B=0.7539),
    '2': ChargingFunction(E=1, B=0.7505),
    '3': ChargingFunction(E=1, B=0.7479),
    '4': ChargingFunction(E=1, B=0.745),
    '5': ChargingFunction(E=1, B=0.7633),
    'Predicted': ChargingFunction(E=1, B=0.82)
}

plotter_second_charging = FunctionPlotter(functions_second_charging, graph_label='Capacitance Charging Curves (820kΩ)')

functions_second_charging_corrected = {
    '1': ChargingFunctionWithLinear(E=1, B=0.7539, C=0.056),
    '2': ChargingFunctionWithLinear(E=1, B=0.7505, C=0.056),
    '3': ChargingFunctionWithLinear(E=1, B=0.7479, C=0.056),
    '4': ChargingFunctionWithLinear(E=1, B=0.745, C=0.056),
    '5': ChargingFunctionWithLinear(E=1, B=0.7633, C=0.056),
    'Predicted': ChargingFunction(E=1, B=0.82)
}

plotter_second_charging_corrected = FunctionPlotter(functions_second_charging_corrected, graph_label='Capacitance Charging Curves with Linear Correction (820kΩ)')



# quadruple comparison plots

plotter_all_runs = QuadFunctionPlotter(functions=[functions_first_discharging, functions_second_discharging, functions_first_charging, functions_second_charging], graph_label='Capacitance Curves Comparison', graph_labels=['470kΩ Discharge Curves', '820kΩ Discharge Curves', '470kΩ Charging Curves', '820kΩ Charging Curves'])

plotter_all_runs_corrected = QuadFunctionPlotter(functions=[functions_second_discharging, functions_second_discharging_corrected, functions_second_charging, functions_second_charging_corrected], graph_label='Capacitance Curves Comparison with Linear Correction', graph_labels=['820kΩ Discharge Curves', '820kΩ Discharge Curves with Linear Correction', '820kΩ Charging Curves', '820kΩ Charging Curves with Linear Correction'])

if __name__ == "__main__":
    # Using a switch statement to allow the user to choose which graph to display
    
    print("Which graph would you like to see?")
    print("1. First Discharge Curves")
    print("2. Second Discharge Curves")
    print("3. Second Discharge Curves with Linear Correction")
    print("4. First Charging Curves")
    print("5. Second Charging Curves")
    print("6. All Curves Comparison")
    print("7. All Curves Comparison with Linear Correction")
    choice = input("Enter the number of your choice: ")
    
    match choice:
        case '1':
            plotter_first_discharge.plot_functions()
        case '2':
            plotter_second_discharge.plot_functions()
        case '3':
            plotter_second_discharge_corrected.plot_functions()
        case '4':
            plotter_first_charging.plot_functions()
        case '5':
            plotter_second_charging.plot_functions()
        case '6':
            plotter_all_runs.plot_functions()
        case '7':
            plotter_all_runs_corrected.plot_functions()
        case _:
            print("Invalid choice. Please enter 1, 2, 3, 4, 5, 6, or 7.")