import json
import pandas as pd
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D  # needed for 3D plotting
import numpy as np

# === 1. Load data ===
# Replace "gym_data.json" with your filename
with open("gym_data.json", "r") as f:
    data = json.load(f)

# === 2. Flatten the JSON into a DataFrame ===
records = []
for muscle, weeks in data.items():
    for week_name, exercises in weeks.items():
        week_num = int(week_name.replace("Week ", ""))  # "Week 1" → 1
        for ex in exercises:
            exercise = ex["Exercise"]
            weights = ex["Weight"]
            reps = ex["Reps"]
            for i, (w, r) in enumerate(zip(weights, reps), start=1):
                records.append({
                    "Muscle": muscle,
                    "Exercise": exercise,
                    "Week": week_num,
                    "Set": i,
                    "Weight": w,
                    "Reps": r
                })

df = pd.DataFrame(records)

# Optional: sort nicely
df = df.sort_values(by=["Muscle", "Exercise", "Week", "Set"])
print(df.head())

# === 3. 3D Plotting ===
exercises = df["Exercise"].unique()

for ex in exercises:
    ex_data = df[df["Exercise"] == ex]

    fig = plt.figure()
    ax = fig.add_subplot(111, projection="3d")

    # Scatter points
    x = ex_data["Week"]
    y = ex_data["Weight"]
    z = ex_data["Reps"]

    # Add small offsets for sets within the same week
    # (so that multiple sets don't overlap on x-axis)
    offsets = (ex_data["Set"] - ex_data["Set"].min()) * 0.1
    x = x + offsets

    ax.scatter(x, y, z, c='b', marker='o', s=50)

    # Labels
    ax.set_title(f"{ex}")
    ax.set_xlabel("Week")
    ax.set_ylabel("Weight (kg)")
    ax.set_zlabel("Reps")

    # Optional: make axis ticks cleaner
    ax.set_xticks(sorted(df["Week"].unique()))
    ax.view_init(elev=20, azim=120)  # nice angle
    plt.tight_layout()
    plt.show()
