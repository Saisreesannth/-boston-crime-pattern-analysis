# Boston Crime Pattern Analysis

An interactive Streamlit web application that analyzes Boston crime incident data (`crime.csv`) to uncover temporal trends, offense distributions, and geographic crime hotspots.

## Key Features
- **Interactive Analysis Filters:** Dynamically slice and filter Boston crime records directly from the Streamlit sidebar.
- **Temporal Pattern Analysis:** Identifies peak crime hours and day/time activity clusters.
- **Top Offense Breakdown:** Ranks the most frequently reported offense categories across the dataset.
- **Geospatial Hotspot Mapping:** Renders an interactive Folium map (`boston_crime_hotspots.html`) highlighting high-incident zones across Boston.

## Visualizations Preview

### Top Reported Crimes
![Top Crimes](top_crimes.png)

### Crimes by Hour of Day
![Crimes by Hour](crimes_by_hour.png)

### Crime Activity Heatmap
![Crime Heatmap](crime_heatmap.png)

## Project Structure
- `pyproject.py` — Main Streamlit dashboard and data visualization script
- `crime.csv` — Boston crime incident dataset
- `boston_crime_hotspots.html` — Interactive Folium hotspot map
- `crimes_by_hour.png`, `crime_heatmap.png`, `top_crimes.png` — Generated analytical charts
- `requirements.txt` — Python package dependencies

## How to Run Locally

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/Saisreesannth/-boston-crime-pattern-analysis.git](https://github.com/Saisreesannth/-boston-crime-pattern-analysis.git)
   cd -boston-crime-pattern-analysis
Install the required libraries:
pip install streamlit pandas matplotlib seaborn folium
Run the Streamlit application:
streamlit run pyproject.py
