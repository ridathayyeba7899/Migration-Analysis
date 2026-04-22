# Skilled Migration Trends from India to Global Markets

An end-to-end data analytics project exploring the trends, destinations, predictions, and sentiments surrounding skilled migration from India. This project incorporates data engineering, exploratory data analysis (EDA), machine learning (predictive modeling), natural language processing (NLP), and an interactive Streamlit dashboard.

## Features
- **Live Data Ingestion**: Fetches API data from the World Bank and Google Trends, with robust static fallbacks.
- **EDA Visualizations**: Interactive Plotly charts mapping out diaspora concentration and sectoral breakdowns.
- **Predictive Modeling**: Time-series forecasting for H-1B visas using Facebook Prophet, and Random Forest classification for destination prediction.
- **NLP Sentiment Analysis**: TextBlob and LDA-based topic modeling on r/ImmigrationIndia discourse.
- **Interactive Dashboard**: A full-featured Streamlit application tying all the insights together.

## Prerequisites
- Python 3.8+ 
- pip (Python package installer)

## Setup Instructions

### 1. Create a Virtual Environment (Recommended)
It is highly recommended to isolate your project dependencies using a virtual environment.

**On Windows:**
```cmd
python -m venv venv
venv\Scripts\activate
```

**On macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 2. Install Dependencies
Install all the required Python packages listed in `requirements.txt`:
```bash
pip install -r requirements.txt
```

### 3. Data Collection Setup
Run the initial data collection script to fetch live API data and populate your `data/live/` directory.

```bash
python fetch_live_data.py
```
*Note: If API rate limits are hit, the script will automatically fallback to generating reliable synthetic data for testing purposes.*

### 4. Exploring the Notebooks
You can launch Jupyter Notebook or use VS Code to interactively explore the analysis steps:
- `02_eda.ipynb`: Exploratory Data Analysis
- `03_modeling.ipynb`: Predictive Models
- `04_nlp_analysis.ipynb`: Natural Language Processing

### 5. Running the Dashboard
To start the interactive Streamlit dashboard, run the following command from the root of the project:

```bash
5
```
This will start a local server and automatically open the dashboard in your default web browser (usually at `http://localhost:8501`).

## Project Structure
```text
migration/
├── fetch_live_data.py       # Data collection script
├── requirements.txt         # Project dependencies
├── 02_eda.ipynb             # Exploratory Data Analysis notebook
├── 03_modeling.ipynb        # Predictive modeling notebook
├── 04_nlp_analysis.ipynb    # NLP & sentiment analysis notebook
├── data/                    
│   ├── live/                # Live/fetched dataset outputs
│   └── static/              # Fallback/synthetic datasets
└── dashboard/               
    └── app.py               # Streamlit application
```
