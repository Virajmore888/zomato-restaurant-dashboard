<div align="center">

# 🍽️ Zomato Restaurant Analysis Dashboard

### *51,148 Bangalore restaurant listings. A live Streamlit web app with real-time filters for ratings, cost, and online ordering trends.*

---

<!-- Tech Stack -->
![Python](https://img.shields.io/badge/Python-3.10%20|%203.11%20|%203.12%20|%203.13-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-1.3+-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-3.4+-11557c?style=for-the-badge&logo=python&logoColor=white)
![Seaborn](https://img.shields.io/badge/Seaborn-0.11+-4c72b0?style=for-the-badge&logo=python&logoColor=white)

<!-- Links -->
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Viraj%20More-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/viraj-uttam-more-a24a80391)
[![Email](https://img.shields.io/badge/Email-Contact%20Me-D14836?style=for-the-badge&logo=gmail&logoColor=white)](mailto:virajmore.data888@gmail.com)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](./LICENSE)

---

**[🚀 Live Dashboard](https://zomato-restaurant-dashboard-luqogpwxegaukhh8c3pmre.streamlit.app/) · [💻 Dashboard Script](https://github.com/Virajmore888/zomato-restaurant-dashboard/blob/main/zomato_dashboard.py) · [📊 Data](https://github.com/Virajmore888/zomato-restaurant-dashboard/blob/main/zomato_subset.csv) · [📦 Requirements](https://github.com/Virajmore888/zomato-restaurant-dashboard/blob/main/requirements.txt) · [🤝 Contributing](CONTRIBUTING.md)**

</div>

---

## 👋 About This Project

This is a **Data Analytics Internship project**: a live **Streamlit web app** built on a cleaned subset of Zomato's Bangalore restaurant listings. It runs entirely in the browser, no notebook, no local setup needed to use it.

Anyone trying to understand a food-delivery market, whether a new restaurant owner, an analyst, or a recruiter skimming a portfolio, usually has to dig through a raw spreadsheet to find basic answers: which areas have the most restaurants, what people typically pay for two, whether online ordering actually correlates with better ratings. This dashboard puts those answers on one screen with live filters, instead of a static notebook full of one-off charts.

The app loads an already-cleaned subset of the original Zomato dataset (no missing values, ratings and cost already numeric) and turns it into a **filterable, real-time dashboard** with key metrics, distribution plots, and a searchable data table, all built with Streamlit, Pandas, Matplotlib, and Seaborn.

> If you just want to see it working, click the **Live Dashboard** link above. The rest of this README covers what's inside and how to run it yourself.

---

## ⚡ TL;DR - What the Dashboard Shows

| # | Insight | Why It Matters |
|---|---------|-----------------|
| 1 | 📊 **51,148 restaurants** across **93 locations** in Bangalore | Large enough sample to spot real city-wide patterns |
| 2 | ⭐ **Average rating: 3.68 / 5** | Gives a quick benchmark for "is this restaurant above or below average" |
| 3 | 💰 **Average cost for two: ₹556** | A fast read on the price point of the typical Bangalore restaurant |
| 4 | 🛵 **~59% of restaurants take online orders** (30,311 of 51,148) | Shows how mainstream online ordering already is in this market |
| 5 | ⭐ Restaurants with online ordering rate slightly higher on average (**3.71 vs 3.63**) | Suggests a mild, not dramatic, link between online order availability and rating |
| 6 | 📍 **BTM, HSR, and Koramangala 5th Block** are the top 3 busiest locations by restaurant count | Highlights where competition (and customer choice) is most concentrated |

---

## 🎯 What Makes This Project Different

Most Zomato-dataset projects stop at a static notebook of charts. This one ships as a live, filterable app.

| Typical Zomato Project | This Project |
|---|---|
| Static Jupyter notebook with fixed charts | Interactive Streamlit dashboard, deployed and live |
| One view of the whole dataset | Sidebar filters for location, online order, and table booking, every chart updates instantly |
| Charts scattered with random colors | Consistent color system (red for ratings, green for cost, blue for locations) so the whole dashboard reads as one design |
| No way to inspect individual rows | Full filtered data table included below the charts |
| Re-run the notebook to see new numbers | Cached data loading (`@st.cache_data`) keeps the app fast even as filters change |

---

## 💡 What's Inside the Dashboard

### 1. 📊 Key Metrics Row
Four live numbers at the top: Total Restaurants, Avg Rating, Avg Cost for Two, and Total Votes, all recalculated instantly based on whatever filters are active.

### 2. ⭐ Rating Distribution
A histogram (with KDE curve) showing how ratings are spread across the filtered restaurants, so you can see if most places cluster around average or if there's a wide spread.

### 3. 💰 Cost for Two Distribution
Same idea, applied to price. Useful for spotting whether a location skews budget, mid-range, or premium.

### 4. 📍 Top 10 Locations by Restaurant Count
A horizontal bar chart of the busiest areas in the filtered data. By default, **BTM (5,071)**, **HSR (2,496)**, and **Koramangala 5th Block (2,481)** lead the city.

### 5. 🛵 Online Order vs Rating
A boxplot comparing rating spread between restaurants that do and don't accept online orders. This is where the 3.71 vs 3.63 average-rating gap shows up visually.

### 6. 📋 Filtered Data Table
The actual rows behind every chart above, so you're never stuck looking only at aggregates.

---

## 📋 Key Metrics At A Glance

| Metric | Value |
|--------|-------|
| **Total Restaurants** | 51,148 |
| **Total Locations** | 93 |
| **Average Rating** | 3.68 / 5 |
| **Average Cost for Two** | ₹556 |
| **Total Votes (all restaurants)** | 14,572,980 |
| **Restaurants with Online Ordering** | 30,311 (59.3%) |
| **Restaurants with Table Booking** | 6,449 (12.6%) |
| **Avg Rating (Online Order = Yes)** | 3.71 |
| **Avg Rating (Online Order = No)** | 3.63 |
| **Top Location by Count** | BTM (5,071 restaurants) |
| **Missing Values in Subset** | 0 (pre-cleaned) |

---

## ⚙️ Technical Architecture

| Technique | Implementation Detail |
|---|---|
| **Data Loading & Caching** | `pandas.read_csv` wrapped in `@st.cache_data` so the CSV is read once and reused across filter changes |
| **Path-Safe File Loading** | CSV is located relative to the script's own folder (`os.path.dirname(__file__)`), so it works regardless of where `streamlit run` is called from |
| **Interactive Filtering** | Sidebar multiselects for Location, Online Order, and Table Booking, applied live with boolean masking via `pandas` |
| **Consistent Visual Design** | Shared color constants (`COLOR_PRIMARY`, `COLOR_SECONDARY`, `COLOR_ACCENT`) applied across every chart via `matplotlib`/`seaborn` |
| **Visualization** | Histograms with KDE, horizontal bar chart, and boxplot, all built with `seaborn` on `matplotlib` axes |
| **Error Handling** | Graceful `st.error()` message and `st.stop()` if the CSV file isn't found, instead of a raw crash |

---

## 🛠️ Skills Demonstrated

`Python` · `Streamlit` · `Pandas` · `Matplotlib` · `Seaborn` · `Data Cleaning` · `Exploratory Data Analysis` · `Interactive Dashboards` · `Data Visualization` · `App Deployment`

---

## 🚀 Try It Live, or Run It Locally

This is a **Streamlit web app**, so the fastest way to use it is the live link, no install needed.

👉 **[Open the Live Dashboard](https://zomato-restaurant-dashboard-luqogpwxegaukhh8c3pmre.streamlit.app/)**

Want to run it on your own machine instead? Follow the steps below.

### Prerequisites
- Python 3.10 to 3.13
- pip

### Step 1: Clone
```bash
git clone https://github.com/Virajmore888/zomato-restaurant-dashboard.git
cd zomato-restaurant-dashboard
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Launch the App
```bash
streamlit run zomato_dashboard.py
```

This starts a local Streamlit server and opens the dashboard automatically in your default browser at `http://localhost:8501`. The app looks for `zomato_subset.csv` in the same folder as the script, so keep both files together.

---

## 📦 Dependencies

📄 [View requirements.txt](https://github.com/Virajmore888/zomato-restaurant-dashboard/blob/main/requirements.txt)

```
streamlit
pandas
matplotlib
seaborn
```

---

## 📊 Dataset At A Glance

| Attribute | Value |
|---|---|
| **Source** | Cleaned subset of the public Zomato Bangalore restaurants dataset |
| **Total Restaurant Records** | 51,148 |
| **Columns** | 7 (`name`, `online_order`, `book_table`, `rate`, `votes`, `location`, `cost_for_two`) |
| **Unique Locations** | 93 |
| **Rating Range** | 1.8 to 4.9 |
| **Cost for Two Range** | ₹40 to ₹6,000 |
| **Missing Values** | 0 (subset is pre-cleaned; ratings and cost already numeric) |

---

## 📂 Repository Structure

```
zomato-restaurant-dashboard/
|
+-- zomato_dashboard.py     # Main Streamlit app
+-- zomato_subset.csv       # Cleaned Bangalore restaurant dataset
+-- requirements.txt        # Python dependencies
+-- CONTRIBUTING.md
+-- .gitignore
+-- README.md
```

---

## 🤝 Connect & Contribute

- 🔗 **LinkedIn:** [Viraj More](https://www.linkedin.com/in/viraj-uttam-more-a24a80391)
- 📧 **Email:** [virajmore.data888@gmail.com](mailto:virajmore.data888@gmail.com)
- 💻 **GitHub:** [zomato-restaurant-dashboard](https://github.com/Virajmore888/zomato-restaurant-dashboard)
- 🚀 **Live App:** [Try the Dashboard](https://zomato-restaurant-dashboard-luqogpwxegaukhh8c3pmre.streamlit.app/)

Found something to improve? Open an **Issue** or submit a **Pull Request**, contributions are welcome.
Read the **[Contributing Guide](CONTRIBUTING.md)** before submitting.

---

## 📄 License

MIT License, see [LICENSE](./LICENSE) for details.

---

<div align="center">

**Built with Python and Streamlit**

*If this project added value, consider leaving a ⭐ on the repo, it helps others find it too.*

</div>
