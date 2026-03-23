# -*- coding: utf-8 -*-
"""
Created on Sat Mar 21 14:16:58 2026

@author: kjcay
"""

import pandas as pd
import matplotlib.pyplot as plt

# Load tornado data
df = pd.read_csv("1999-2024_actual_tornadoes.csv")

# Create intensity categories
df["Intensity_Group"] = df["mag"].apply(lambda x: "EF0–EF2" if x <= 2 else "EF3+")

# Count tornadoes by state and intensity
state_counts = df.groupby(["st", "Intensity_Group"]).size().unstack(fill_value=0)

# Plot stacked bar graph
state_counts.plot(kind="bar", stacked=True)

plt.xlabel("State")
plt.ylabel("Number of Tornadoes")
plt.title("Tornado Counts by State and Intensity (1999–2024)")

# Make x-axis labels smaller
plt.xticks(fontsize=8)

plt.legend(title="Intensity")
plt.show()