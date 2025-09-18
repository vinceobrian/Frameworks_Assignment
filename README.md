# COVID-19 Data Exploration & Streamlit App

This repository contains my **Python Frameworks Assignment** where I explore the COVID-19 `metadata.csv` dataset and build a simple Streamlit dashboard to present insights. This project focuses on **data cleaning, visualization, and web app development** using Python.

---

## Project Overview

The project is divided into five key parts:

1. **Data Loading & Exploration**

   * Load `metadata.csv` into a Pandas DataFrame
   * Inspect data structure, column types, and missing values

2. **Data Cleaning & Preparation**

   * Remove rows with missing `title`, `abstract`, or `publish_time`
   * Convert `publish_time` to datetime format
   * Extract `year` for time-based analysis
   * Add `abstract_word_count` column

3. **Data Analysis & Visualization**

   * Count papers by publication year
   * Identify top 10 journals
   * Generate a word cloud from paper titles
   * Visualize results with Matplotlib & Seaborn

4. **Streamlit Web Application**

   * Interactive year range slider
   * Bar chart of publications by year
   * Bar chart of top journals
   * Display a sample of the filtered dataset

5. **Documentation & Reflection**

   * Clear, commented code
   * README with instructions
   * Reflection on insights and challenges

---

## Project Structure

```
Frameworks_Assignment/
│── README.md
│── analysis.py            # Data loading, cleaning, visualization
│── app.py                 # Streamlit dashboard
│── requirements.txt       # Dependencies
│── .gitignore             # Ignored files and folders
│── data/
│   └── metadata.csv       # (Ignored by Git, download separately)
```

---

## Tools & Libraries

* **Python 3.7+**
* **Pandas** → Data loading & cleaning
* **Matplotlib & Seaborn** → Visualization
* **WordCloud** → Title word frequency visualization
* **Streamlit** → Interactive dashboard

---

## How to Run This Project

### 1 Install Dependencies

```bash
pip install -r requirements.txt
```

### 2 Run the Analysis Script

```bash
python analysis.py
```

This will generate visualizations (`.png` files) and print summary statistics.

### 3 Launch the Streamlit App

```bash
streamlit run app.py
```

Then open the local URL shown in the terminal (usually `http://localhost:8501`).

---

## Key Insights

* **Publications peaked in 2020** during the pandemic's early research wave
* **Top journals** consistently published high-impact COVID-19 research
* Frequent words in titles included **COVID**, **SARS-CoV-2**, **pandemic**, reflecting dataset relevance

---

## Reflection

This assignment helped me practice:

* Cleaning and exploring real-world datasets
* Creating clear visualizations
* Building and deploying an interactive Streamlit app

**Challenges faced:**

* Handling missing data without losing valuable records
* Optimizing performance for large CSV files

**Learning outcome:**

* Improved confidence in Pandas operations, data cleaning, and visualization
* Learned to integrate Python data workflows into a web dashboard for better data storytelling

---

## Notes

* The full `metadata.csv` file is large, so it is **ignored in this repository**. Download it from [Kaggle: COVID-19 Research Challenge](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge) and place it inside the `data/` folder before running the scripts.
