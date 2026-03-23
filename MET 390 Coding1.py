# -*- coding: utf-8 -*-
"""
Created on Sat Mar 21 14:07:41 2026

@author: kjcay
"""

import pandas as pd
import matplotlib.pyplot as plt

# Load the tornado dataset
df = pd.read_csv("1999-2024_actual_tornadoes.csv")

# Create a category column for intensity groups
df["Intensity_Group"] = df["mag"].apply(lambda x: "EF0–EF2" if x <= 2 else "EF3+")

# Count tornadoes in each group
counts = df["Intensity_Group"].value_counts().sort_index()

# Create bar graph
plt.bar(counts.index, counts.values)
plt.xlabel("Tornado Intensity Group")
plt.ylabel("Number of Tornadoes")
plt.title("Tornado Counts by Intensity (1999–2024)")
plt.show()