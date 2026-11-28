
import random
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from pathlib import Path
from matplotlib.patches import Patch
from final_project.city import City


# Set random seeds for reproducibility
random.seed(42)
np.random.seed(42)

# Simulation parameters
size = 10
months = 180

area_rates = {
    0: (100, 200),
    1: (50, 250),
    2: (250, 350),
    3: (150, 450)
}

# Create and initialize the city
city = City(size, area_rates)
city.initialize()

# Store the number of active hosts
active_hosts = [len(city.hosts)]

# Run the simulation for 180 months
for month in range(months):

    city.iterate()

    active = sum(
        1 for host in city.hosts if len(host.assets) > 0
    )

    active_hosts.append(active)

# Calculate the final wealth of each host
wealth_data = []

for host in city.hosts:

    property_value = 0

    for place_id in host.assets:

        place = city.places[place_id]

        latest_price = place.price[max(place.price)]

        property_value += latest_price

    wealth = host.profits + property_value

    wealth_data.append({
        "host_id": host.host_id,
        "area": host.area,
        "wealth": wealth
    })

# Create a DataFrame and sort hosts by wealth
wealth_df = pd.DataFrame(wealth_data)

wealth_df = wealth_df.sort_values(
    by="wealth",
    ascending=True
).reset_index(drop=True)

# Create the reports folder if necessary
reports = Path(__file__).resolve().parent / "reports"
reports.mkdir(exist_ok=True)


# GRAPH 1: FINAL WEALTH DISTRIBUTION

area_colors = {
    0: "seagreen",
    1: "orange",
    2: "steelblue",
    3: "mediumpurple"
}

colors = wealth_df["area"].map(area_colors)

plt.figure(figsize=(12, 6))

plt.bar(
    range(1, len(wealth_df) + 1),
    wealth_df["wealth"],
    color=colors
)

plt.title("Host Wealth Distribution after 15 Years")
plt.xlabel("Hosts ranked by wealth")
plt.ylabel("Total wealth (€)")

legend_elements = [
    Patch(color=color, label=f"Area {area}")
    for area, color in area_colors.items()
]

plt.legend(handles=legend_elements)

plt.ticklabel_format(
    style="plain",
    axis="y"
)

plt.tight_layout()

plt.savefig(
    reports / "graph1.png",
    dpi=300
)

plt.close()


# GRAPH 2: EVOLUTION OF MARKET CONCENTRATION

years = np.arange(months + 1) / 12

plt.figure(figsize=(10, 6))

plt.plot(
    years,
    active_hosts,
    color="steelblue",
    linewidth=2
)

plt.title("Evolution of Active Hosts over 15 Years")
plt.xlabel("Years")
plt.ylabel("Number of active hosts")

plt.xlim(0, 15)
plt.ylim(0, size ** 2 + 5)

plt.xticks(range(16))

plt.grid(alpha=0.3)

plt.tight_layout()

plt.savefig(
    reports / "graph2_v0.png",
    dpi=300
)

plt.close()

# Print simulation results
print("Simulation completed successfully.")
print("Initial active hosts:", active_hosts[0])
print("Final active hosts:", active_hosts[-1])
print("Graphs saved in the reports folder.")
