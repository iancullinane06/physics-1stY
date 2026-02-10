import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

# Load the CSV file
file_path = "Inertia results.csv"
data = pd.read_csv(file_path)

# Rename columns to denote variables by letters
data.rename(columns={
    "Volume": "V",
    "Mass": "M",
    "Density": "D",
    "Avg Density": "AD",
    "Ratio": "r",
    "Acceleration": "A",
    "Radius": "R"
}, inplace=True)

# Create new variables by multiplying existing ones to calculate inertia
data["V-1"] = 1 / data["V"]  # Inverse of Volume
data["Dr"] = data["D"] * data["r"]  # Density * Ratio
data["MA"] = data["M"] * data["A"]  # Mass * Acceleration
data["VA"] = data["V"] * data["A"]  # Volume * Acceleration
data["MD"] = data["M"] * data["D"]  # Mass * Density
data["rR"] = data["r"] * data["R"]  # Ratio * Radius
data["Vr"] = data["V"] * data["r"]  # Volume * Ratio
data["MR^2"] = data["M"] * (data["R"] ** 2)  # Mass * Radius^2

# Calculate the correlation matrix for the new dataset
correlation_matrix = data.corr()

# Mask the upper triangle of the heatmap
mask = np.triu(np.ones_like(correlation_matrix, dtype=bool))

# Additional masking for variables with the same base letter
columns = correlation_matrix.columns
for i, col1 in enumerate(columns):
    for j, col2 in enumerate(columns):
        if i < j:  # Only consider upper triangle
            if col1[0] == col2[0] and col1 != col2:  # Check if they share the same base letter but are not the same variable
                mask[i, j] = True

# Set up the matplotlib figure
plt.figure(figsize=(12, 10))

# Create a heatmap using seaborn with the mask applied
sns.heatmap(correlation_matrix, mask=mask, annot=True, fmt=".2f", cmap="coolwarm", cbar=True)

# Add a title
plt.title("Correlation Matrix (Filtered)")

# Add a legend for variable meanings
plt.figtext(0.5, -0.1, "Legend: V = Volume, M = Mass, D = Density, AD = Avg Density, R = Ratio, A = Acceleration, r = Radius", 
            wrap=True, horizontalalignment='center', fontsize=10)

# Show the plot
plt.tight_layout()
plt.show()