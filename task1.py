import pandas as pd
import matplotlib.pyplot as plt

# Load the main dataset
df = pd.read_csv(
    "data/population.csv",      
     skiprows=4
)

# Load metadata
meta = pd.read_csv(
    "data/Metadata_Country_API_SP.POP.TOTL_DS2_en_csv_v2_38144.csv"
)

# Keep only actual countries
countries = meta[meta["Region"].notna()]["Country Code"]
df = df[df["Country Code"].isin(countries)]

# Select required columns
population = df[["Country Name", "2023"]].dropna()
population["2023"] = pd.to_numeric(population["2023"])

# Get top 10 populated countries
top10 = population.sort_values(by="2023", ascending=False).head(10)

# Create chart
plt.figure(figsize=(12, 6))
bars = plt.bar(top10["Country Name"], top10["2023"], color="steelblue")

plt.title("Top 10 Most Populated Countries (2023)", fontsize=15)
plt.xlabel("Country")
plt.ylabel("Population")
plt.xticks(rotation=45)

# Add values on top of bars
for bar in bars:
    y = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width()/2,
        y,
        f"{y/1e9:.2f}B",
        ha="center",
        va="bottom",
        fontsize=9
    )

plt.tight_layout()

plt.savefig("output/top10_population.png", dpi=300)

print("Image saved successfully!")

plt.show()