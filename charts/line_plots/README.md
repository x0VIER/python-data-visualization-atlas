# Simple Line Plot

This script demonstrates how to create a basic line plot using `matplotlib`, a fundamental library for data visualization in Python. Line plots are ideal for visualizing trends over time or ordered categories.

## Purpose

*   To illustrate the creation of a simple line plot.
*   To show how to customize plot elements like title, labels, and markers.
*   To provide a foundational example for time-series data or sequential data visualization.

## Installation

1.  **Clone the `python-data-visualization-atlas` repository:**
    ```bash
    git clone https://github.com/x0VIER/python-data-visualization-atlas.git
    cd python-data-visualization-atlas
    ```
2.  **Navigate to the script directory:**
    ```bash
    cd charts/line_plots
    ```
3.  **Install dependencies:** This script requires `matplotlib` and `numpy`. You can install them using `pip`:
    ```bash
    pip install -r requirements.txt
    ```

## Usage

To run the script, execute it from your terminal:

```bash
python simple_line_plot.py
```

The script will generate two example line plots: a sine wave and a simple growth over time chart.

## Core Logic Explained

1.  **`import matplotlib.pyplot as plt` and `import numpy as np`**: Imports the necessary libraries. `matplotlib.pyplot` is used for plotting, and `numpy` is used for numerical operations, especially for generating sample data.
2.  **`generate_simple_line_plot(...)` function**: This function takes `x_data`, `y_data`, `title`, `x_label`, and `y_label` as arguments.
3.  **`plt.figure(figsize=(10, 6))`**: Creates a new figure and sets its size for better readability.
4.  **`plt.plot(x_data, y_data, ...)`**: This is the core function call that generates the line plot. It takes x and y coordinates, and optional arguments for `marker` (to show data points), `linestyle` (to define the line style), and `color`.
5.  **`plt.title(...)`, `plt.xlabel(...)`, `plt.ylabel(...)`**: Sets the title and axis labels for clarity.
6.  **`plt.grid(True)`**: Adds a grid to the plot, which can help in reading values.
7.  **`plt.show()`**: Displays the generated plot.

## Potential Enhancements

*   Add options for saving the plot to a file (e.g., PNG, PDF).
*   Allow customization of line styles, colors, and markers via command-line arguments or a configuration file.
*   Implement interactive features using libraries like Plotly or Bokeh.
*   Extend to plot multiple lines on the same chart.
*   Add error handling for invalid input data.

