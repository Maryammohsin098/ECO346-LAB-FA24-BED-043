"""ECO346 Lab, W1 (earlier year): 2018 solar share beside the 2023 map.
FA24-BED-043. Run from the repository root:  python code/lab_world.py
"""
import io
import urllib.request
from pathlib import Path

import geopandas as gpd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import Patch

BASE = "https://raw.githubusercontent.com/rafi-amiruddin/DVTE/main/data/"
FOCUS = "COM"                      # k = 43, Comoros
GREY = "#cfcfcf"
EE = "EPSG:8857"
FIG = Path(__file__).resolve().parents[1] / "figures"
FIG.mkdir(exist_ok=True)
CM = LinearSegmentedColormap.from_list("ylor_t", plt.cm.YlOrRd(np.linspace(0.12, 1, 256)))

solar = pd.read_csv(BASE + "external/owid_energy_solar.csv")
world = gpd.read_file(io.BytesIO(urllib.request.urlopen(BASE + "geo/world_ne110.gpkg").read()))

maps = {}
for year in (2018, 2023):
    s = solar[(solar["year"] == year) & solar["solar_share_elec"].notna()
              & solar["iso_code"].notna()
              & ~solar["iso_code"].astype(str).str.startswith("OWID_")]
    w = world.merge(s[["iso_code", "solar_share_elec"]], left_on="ISO_A3_EH",
                    right_on="iso_code", how="left")
    print(f"{year}: countries with a value {len(s)} | map units with a value "
          f"{w['solar_share_elec'].notna().sum()}")
    fv = s.loc[s["iso_code"] == FOCUS, "solar_share_elec"]
    print(f"{year}: {FOCUS} value =", fv.iloc[0] if len(fv) else "no value")
    maps[year] = w[w["CONTINENT"] != "Antarctica"]

# one common colour scale for both years
vmax = float(np.ceil(max(m["solar_share_elec"].max() for m in maps.values()) / 5) * 5)
for year, m in maps.items():
    print(year, "max", round(m["solar_share_elec"].max(), 1),
          "median", round(m["solar_share_elec"].median(), 2))
print("common scale: 0 to", vmax)

fig, axes = plt.subplots(2, 1, figsize=(10, 11))
for ax, year in zip(axes, (2018, 2023)):
    g = maps[year].to_crs(EE)
    g[g["solar_share_elec"].isna()].plot(ax=ax, color=GREY, edgecolor="white", lw=0.2)
    g[g["solar_share_elec"].notna()].plot(ax=ax, column="solar_share_elec", cmap=CM,
                                          vmin=0, vmax=vmax, edgecolor="#777777", lw=0.25)
    ax.set_title(str(year), fontsize=11)
    ax.set_axis_off()
axes[1].legend(handles=[Patch(facecolor=GREY, label="No data")], loc="lower left", frameon=False)
sm = plt.cm.ScalarMappable(cmap=CM, norm=plt.Normalize(0, vmax))
cb = fig.colorbar(sm, ax=axes, orientation="horizontal", fraction=0.03, pad=0.03, shrink=0.5)
cb.set_label("Solar share of electricity generation (%), same scale on both maps")
fig.suptitle("Share of electricity generated from solar power, 2018 and 2023", fontsize=12)
fig.text(0.5, 0.03, "Source: Our World in Data (Ember). Projection: Equal Earth (EPSG:8857). "
         "Antarctica not shown.", ha="center", fontsize=7.5)
fig.savefig(FIG / "lab_w1_solar_2018_2023.svg", bbox_inches="tight")
