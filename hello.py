import matplotlib.pyplot as plt
import numpy as np

# Create some sample data
x = np.linspace(0, 10, 100)  # Creates 100 points from 0 to 10
y = np.sin(x)                # Calculate sine for each point

# Create the plot
plt.figure(figsize=(8, 6))   # Set the figure size
plt.plot(x, y, label='sin(x)')
plt.title('A Simple Sine Wave')
plt.xlabel('x')
plt.ylabel('sin(x)')
plt.grid(True)
plt.legend()

# Display the plot
plt.show()