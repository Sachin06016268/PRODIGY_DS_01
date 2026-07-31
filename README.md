# PRODIGY INFOTECH DATA SCIENCE INTERNSHIP

## Task 1: Population Distribution Visualization

### Objective
Create a bar chart to visualize the population distribution using the World Bank Population Dataset.

### Dataset
- **Source:** World Bank
- **Dataset:** Population, Total (SP.POP.TOTL)

### Technologies Used
- Python
- Pandas
- Matplotlib

### Project Structure

```
PRODIGY_DS_01
│
├── data
│   ├── population.csv
│   └── Metadata_Country_API_SP.POP.TOTL_DS2_en_csv_v2_38144.csv
│
├── output
│   └── top10_population.png
│
├── task1.py
├── README.md
└── requirements.txt
```

### Steps Performed
1. Loaded the World Bank Population dataset.
2. Removed regional and aggregate entries using the metadata file.
3. Filtered the dataset to include only countries.
4. Extracted the population data for the year 2023.
5. Sorted countries by population.
6. Visualized the top 10 most populated countries using a bar chart.
7. Saved the generated visualization as a PNG image.

### Libraries Used
- pandas
- matplotlib

### Output

![Top 10 Population Chart](output/top10_population.png)

### Conclusion
This project demonstrates how to use Python, Pandas, and Matplotlib to clean, process, and visualize population data from the World Bank dataset.