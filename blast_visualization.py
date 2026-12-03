
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Load BLAST results
df = pd.read_csv("BLAST_Analysis_Results.csv")

# Convert columns into numeric values
df["Identity (%)"] = pd.to_numeric(
    df["Identity (%)"], errors="coerce"
)
df["E-value"] = pd.to_numeric(
    df["E-value"], errors="coerce"
)
df["Bit Score"] = pd.to_numeric(
    df["Bit Score"], errors="coerce"
)

# Create three graphs
fig, axes = plt.subplots(1, 3, figsize=(23, 7))

# GRAPH 1: Percentage identity
axes[0].hist(
    df["Identity (%)"].dropna(),
    bins=20,
    edgecolor="black"
)
axes[0].set_title("Percentage Identity Distribution")
axes[0].set_xlabel("Identity (%)")
axes[0].set_ylabel("Number of Alignments")

# GRAPH 2: E-value distribution
valid_evalues = df["E-value"].dropna()

zero_count = (valid_evalues == 0).sum()
nonzero_evalues = valid_evalues[valid_evalues > 0]

if len(nonzero_evalues) > 0:
    transformed = -np.log10(nonzero_evalues)

    axes[1].hist(
        transformed,
        bins=20,
        edgecolor="black"
    )
    axes[1].set_xlabel("-log10(E-value)")
else:
    axes[1].text(
        0.5, 0.5,
        "No non-zero E-values",
        ha="center",
        va="center"
    )

axes[1].set_title(
    f"E-value Distribution\nZero E-values: {zero_count}"
)
axes[1].set_ylabel("Number of Alignments")

# GRAPH 3: Top 10 matching sequences
top10 = (
    df.groupby(
        ["Accession", "Organism / Description"],
        dropna=False
    )["Bit Score"]
    .max()
    .reset_index()
    .nlargest(10, "Bit Score")
    .sort_values("Bit Score")
)

axes[2].barh(
    top10["Accession"].astype(str),
    top10["Bit Score"],
    edgecolor="black"
)

axes[2].set_title("Top 10 Matches by Bit Score")
axes[2].set_xlabel("Highest Bit Score")
axes[2].set_ylabel("")
axes[2].set_xlim(left=0)
# Adjust layout
plt.tight_layout()

# SAVE THE GRAPH IMAGE
plt.savefig(
    "BLAST_Improved_Analysis_Graphs.png",
    dpi=300,
    bbox_inches="tight"
)

# Display graphs
plt.show()

print("All three graphs generated successfully!")
print("Zero E-values:", zero_count)
print("Graph saved as BLAST_Improved_Analysis_Graphs.png")

