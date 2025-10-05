import matplotlib.pyplot as plt
import numpy as np

def generate_simple_line_plot(x_data, y_data, title="Simple Line Plot", x_label="X-axis", y_label="Y-axis"):
    """
    Generates and displays a simple line plot.

    Args:
        x_data (list or np.array): Data for the x-axis.
        y_data (list or np.array): Data for the y-axis.
        title (str): Title of the plot.
        x_label (str): Label for the x-axis.
        y_label (str): Label for the y-axis.
    """
    plt.figure(figsize=(10, 6))
    plt.plot(x_data, y_data, marker=\'o\', linestyle=\'-\' , color=\'skyblue\')
    plt.title(title)
    plt.xlabel(x_label)
    plt.ylabel(y_label)
    plt.grid(True)
    plt.show()

if __name__ == "__main__":
    # Example Usage
    x = np.linspace(0, 10, 100)
    y = np.sin(x)

    generate_simple_line_plot(x, y, "Sine Wave", "Angle (radians)", "Amplitude")

    x2 = [1, 2, 3, 4, 5]
    y2 = [2, 4, 5, 4, 6]
    generate_simple_line_plot(x2, y2, "Growth Over Time", "Time (units)", "Value")

