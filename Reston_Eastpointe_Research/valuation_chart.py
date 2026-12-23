import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Locate our database
folder = Path(__file__).resolve().parent

# Retrieve historical assessments using SQL
with sqlite3.connect(folder / "eastpointe.sqlite") as conn:
    df = pd.read_sql_query("""
        SELECT tax_year, land_usd, building_usd, total_usd
        FROM assessments
        WHERE tax_year >= 2016
        ORDER BY tax_year
    """, conn)

# Create our chart
fig, ax = plt.subplots(figsize=(10, 6))

ax.plot(
    df["tax_year"],
    df["total_usd"] / 1000000,
    marker="o",
    color="#173F5F",
    linewidth=2.5,
    label="Total assessment"
)

ax.axhline(
    y=38,
    color="#B94A48",
    linestyle="--",
    label="Original mortgage principal"
)

ax.set_title(
    "Reston Eastpointe: Property Value vs. Original Debt",
    loc="left",
    fontweight="bold"
)

ax.set_ylabel("USD millions")
ax.set_xticks(df["tax_year"])
ax.grid(axis="y", alpha=0.2)
ax.legend(frameon=False)

fig.text(
    0.12, 0.02,
    "Source: Fairfax County assessments; SEC CMBS filings.",
    fontsize=9,
    color="gray"
)

fig.tight_layout(rect=[0, 0.06, 1, 1])

fig.savefig(
    folder / "valuation_chart.png",
    dpi=300,
    bbox_inches="tight"
)

print("Chart created successfully!")