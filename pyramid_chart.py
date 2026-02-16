"""
=============================================================
  POPULATION PYRAMID CHART TUTORIAL (using Matplotlib)
=============================================================

"""

# ── Step 1: Import libraries ──────────────────────────────
# matplotlib.pyplot -> plotting
# numpy             -> convenient array operations for bar positions
import matplotlib.pyplot as plt
import numpy as np


# ── Step 2: Define your data ─────────────────────────────
# Each row is one age group. Provide the male and female
# population counts (or percentages) for that group.
# Age groups should be listed from youngest to oldest.

age_groups = [
    "0-4",
    "5-9",
    "10-14",
    "15-19",
    "20-24",
    "25-29",
    "30-34",
    "35-39",
    "40-44",
    "45-49",
    "50-54",
    "55-59",
    "60-64",
    "65-69",
    "70-74",
    "75-79",
    "80-84",
    "85+",
]

# Population in thousands (sample data — replace with your own).
male_pop = [
    3200, 3100, 3000, 3050, 3400, 3600, 3500,
    3300, 3100, 2900, 2700, 2400, 2000, 1600,
    1100, 700, 400, 200,
]

female_pop = [
    3100, 3000, 2900, 2950, 3300, 3500, 3450,
    3250, 3050, 2850, 2650, 2350, 2050, 1700,
    1200, 800, 500, 300,
]


# ── Step 3: Convert to numpy arrays ─────────────────────
# We make male values NEGATIVE so they extend to the LEFT.
# This is the core trick that creates the back-to-back effect.
male_pop = np.array(male_pop)
female_pop = np.array(female_pop)

# Negative values push bars to the left of the centre line.
male_neg = -male_pop


# ── Step 4: Set up bar positions ─────────────────────────
# One bar per age group, evenly spaced along the y-axis.
y_pos = np.arange(len(age_groups))  # [0, 1, 2, ..., 17]
bar_height = 0.85  # slight gap between bars (1.0 = no gap)


# ── Step 5: Choose colors ───────────────────────────────
# Pick any two contrasting colors for the two categories.
male_color = "#4a90d9"    # blue
female_color = "#e75480"  # pink



# ── Step 6: Create the figure and axes ───────────────────
fig, ax = plt.subplots(figsize=(10, 8))


# ── Step 7: Draw the bars ────────────────────────────────
# barh() draws horizontal bars.
# Males go left (negative values), females go right (positive).

ax.barh(
    y_pos,              # vertical positions
    male_neg,           # negative widths -> bars extend left
    height=bar_height,
    color=male_color,
    edgecolor="white",  # thin white border between bars
    linewidth=0.5,
    label="Male",       # label for the legend
)

ax.barh(
    y_pos,
    female_pop,         # positive widths -> bars extend right
    height=bar_height,
    color=female_color,
    edgecolor="white",
    linewidth=0.5,
    label="Female",
)


# ── Step 8: Format the x-axis (population) ──────────────
# The raw x-values are negative on the left and positive on
# the right. We override the tick labels to show absolute
# numbers so the chart reads naturally on both sides.

# Find a nice max limit (round up to nearest 500).
max_val = max(male_pop.max(), female_pop.max())
x_limit = int(np.ceil(max_val / 500) * 500)

ax.set_xlim(-x_limit, x_limit)

# Create tick positions and labels showing absolute values.
tick_step = 1000  # adjust for your data range
ticks = np.arange(-x_limit, x_limit + 1, tick_step)
tick_labels = [f"{abs(t):,}" for t in ticks]  # e.g. "3,000" not "-3,000"

ax.set_xticks(ticks)
ax.set_xticklabels(tick_labels, fontsize=9)
ax.set_xlabel("Population (thousands)", fontsize=11, labelpad=10)


# ── Step 9: Format the y-axis (age groups) ──────────────
ax.set_yticks(y_pos)
ax.set_yticklabels(age_groups, fontsize=10)
ax.set_ylabel("Age Group", fontsize=11, labelpad=10)


# ── Step 10: Add a vertical centre line ─────────────────
# A thin line at x=0 visually separates the two sides.
ax.axvline(x=0, color="black", linewidth=0.8)


# ── Step 11: Add legend ─────────────────────────────────
# Place it in the upper-left so it doesn't overlap bars.
ax.legend(loc="upper left", fontsize=11, frameon=True)


# ── Step 12: Add a title ────────────────────────────────
ax.set_title(
    "Population Pyramid — Sample Data",
    fontsize=16,
    fontweight="bold",
    pad=15,
)


# ── Step 13: Style clean-up ─────────────────────────────
# Remove the top and right border lines ("spines") for a
# cleaner, more modern look. Keep bottom and left.
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

# Optional: light grid lines on the x-axis for readability.
ax.xaxis.grid(True, linestyle="--", alpha=0.3)
ax.set_axisbelow(True)  # grid behind the bars

# Tight layout prevents labels from being clipped.
plt.tight_layout()

#show the plot 
plt.show()


"""
=============================================================
  HOW TO CUSTOMISE THIS FOR YOUR OWN DATA
=============================================================

  1. SWAP IN YOUR DATA
     - Replace `age_groups`, `male_pop`, and `female_pop`
       with your own lists. They must all be the same length.
     - Data can be raw counts or percentages — just update
       the x-axis label accordingly.

  2. ADD / REMOVE AGE GROUPS
     - Simply add or remove entries from all three lists.
       The chart adapts automatically.

  3. CHANGE CATEGORIES
     - Population pyramids don't have to be male/female.
       Use any two groups (e.g., "Urban" vs "Rural",
       "2020" vs "2024" for comparison over time).
     - Update the `label=` arguments and colors.

  4. CHANGE COLORS
     - Edit `male_color` and `female_color` in Step 5.
     - Use any hex code, named color, or RGB tuple.

  5. ADJUST FIGURE SIZE
     - Change `figsize=(10, 8)` in Step 6.

  6. USE PERCENTAGES INSTEAD OF COUNTS
     - Divide each value by the total population:
         total = sum(male_pop) + sum(female_pop)
         male_pop  = [v / total * 100 for v in male_pop]
         female_pop = [v / total * 100 for v in female_pop]
     - Update the x-axis label to "Percentage (%)".
=============================================================
"""
