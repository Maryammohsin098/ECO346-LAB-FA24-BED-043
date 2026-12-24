"""ECO346 Lab, D1 (stricter threshold): FIES >= 5 beside FIES >= 4.
FA24-BED-043. Run from the repository root:  python code/lab_district.py
"""
import io
import urllib.request
from pathlib import Path

import geopandas as gpd
import mapclassify as mc
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.colors import ListedColormap
from matplotlib.patches import Patch

BASE = "https://raw.githubusercontent.com/rafi-amiruddin/DVTE/main/data/"
FOCUS = 211                        # k = 43, Hafizabad
PROJ = "+proj=aea +lat_1=24 +lat_2=36 +lat_0=30 +lon_0=69 +datum=WGS84 +units=m"
GREY = "#c9c9c9"
PAL5 = ["#ffffb2", "#fecc5c", "#fd8d3c", "#f03b20", "#bd0026"]
FIG = Path(__file__).resolve().parents[1] / "figures"
FIG.mkdir(exist_ok=True)

hh = pd.read_csv(BASE + "pslm_hh_subset.csv")
codes = pd.read_csv(BASE + "geo/pslm2019_district_codes.csv").set_index("dist_code")
geo = gpd.read_file(io.BytesIO(urllib.request.urlopen(
    BASE + "geo/pak_districts_pslm2019.gpkg").read())).to_crs(PROJ)
hh = hh[hh["fies_raw"].notna()]

def analyse(cut):
    """Weighted district share with fies_raw >= cut, and 5 Fisher-Jenks classes."""
    w_ins = (hh["hhweight"] * (hh["fies_raw"] >= cut)).groupby(hh["dist_code"]).sum()
    share = 100 * w_ins / hh.groupby("dist_code")["hhweight"].sum()
    jenks = mc.FisherJenks(share.to_numpy(), k=5)
    return share, jenks, pd.Series(jenks.yb, index=share.index)

res = {cut: analyse(cut) for cut in (4, 5)}
for cut, (share, jenks, cls) in res.items():
    print(f"fies_raw >= {cut}: range {share.min():.1f}-{share.max():.1f} | breaks "
          f"{[round(float(b), 1) for b in jenks.bins]} | class sizes {jenks.counts.tolist()}")
    print(f"   focus share {share[FOCUS]:.1f}% | class {cls[FOCUS] + 1}")
change = res[5][2] - res[4][2]
print("districts moving down / same / up:", int((change < 0).sum()),
      int((change == 0).sum()), int((change > 0).sum()))

small = codes.index[codes["n_households"] < 50]
unsurveyed = geo[~geo["dist_code"].isin(res[4][0].index)]
print("small districts:", len(small), "| unsurveyed map units:", len(unsurveyed))
print(unsurveyed["district"].tolist())

fig, axes = plt.subplots(1, 2, figsize=(15, 9))
titles = {4: "Assignment 4: fies_raw >= 4", 5: "Lab change: fies_raw >= 5"}
for ax, (cut, (share, jenks, cls)) in zip(axes, res.items()):
    g = geo.assign(cls=geo["dist_code"].map(cls))
    g[g["cls"].isna()].plot(ax=ax, color=GREY, edgecolor="white", lw=0.3)
    for i in range(5):
        part = g[g["cls"] == i]
        if len(part):
            part.plot(ax=ax, color=PAL5[i], edgecolor="white", lw=0.3)
    g[g["dist_code"].isin(small)].plot(ax=ax, facecolor="none", edgecolor="black",
                                       lw=0.4, hatch="/////")
    g[g["dist_code"] == FOCUS].boundary.plot(ax=ax, color="blue", lw=1.5)
    for geom in unsurveyed.geometry:
        p = geom.representative_point()
        ax.text(p.x, p.y, "not\nsurveyed", fontsize=5.5, ha="center", va="center", style="italic")
    edges = [share.min()] + list(jenks.bins)
    handles = [Patch(facecolor=PAL5[i], label=f"{edges[i]:.1f} to {edges[i+1]:.1f}")
               for i in range(5)]
    handles += [Patch(facecolor=GREY, label="Not surveyed"),
                Patch(facecolor="white", edgecolor="black", hatch="/////",
                      label="Fewer than 50 households"),
                Patch(facecolor="none", edgecolor="blue", label="Hafizabad")]
    ax.legend(handles=handles, title="% of households food insecure", loc="upper center",
              bbox_to_anchor=(0.5, 0.0), ncol=3, frameon=False, fontsize=8)
    ax.set_title(titles[cut], fontsize=11)
    ax.set_axis_off()
fig.suptitle("Food-insecure households by district, PSLM 2019-20 (Fisher-Jenks, 5 classes)",
             fontsize=12)
fig.text(0.5, -0.01, "Source: PSLM 2019-20 (Pakistan Bureau of Statistics), FIES module; household "
         "weights applied. Albers equal-area conic (24N, 36N; 69E). Each map has its own breaks.",
         ha="center", fontsize=8)
fig.savefig(FIG / "lab_d1_threshold.svg", bbox_inches="tight")
