# 📈 Trader Performance vs Market Sentiment Analysis

An end-to-end **Data Science / Analytics project** analyzing how Bitcoin market sentiment influences trader behavior and profitability on Hyperliquid.

Built using **Python, Pandas, NumPy, Matplotlib, Seaborn, Scikit-learn, Streamlit, and Jupyter Notebook**.

This project combines the **Fear & Greed Index** with historical trader activity data to uncover how trader profitability, trade frequency, position sizing, and behavior change across different market sentiment conditions.

---

## 🚀 Project Objective

To analyze whether market sentiment phases such as:

- Extreme Fear
- Fear
- Neutral
- Greed
- Extreme Greed

have measurable impact on:

- Trader Profitability (Closed PnL)
- Win Rate
- Trade Frequency
- Position Size
- Buy / Sell Behavior
- Trader Segments

The final goal is to derive practical strategy recommendations for smarter trading decisions.

---

## 📌 Key Features

### 📊 Sentiment + Trade Data Integration
Merged Fear & Greed Index data with Hyperliquid historical trading records using daily timestamps.

### 🧹 Data Cleaning & Preprocessing
- Removed duplicates  
- Handled timestamp conversions  
- Standardized columns  
- Prepared analytical features

### 📈 Exploratory Data Analysis
Studied:

- Closed PnL distribution
- Trade size patterns
- Buy vs Sell behavior
- Sentiment frequencies

### 📉 Sentiment vs Performance Analysis
Compared trader outcomes during Fear / Greed market conditions.

### 👥 Trader Segmentation
Created trader groups such as:

- Large Traders
- Small Traders

### 🤖 Machine Learning Bonus
Built a predictive model to estimate trader profitability using sentiment + behavior features.

### 🔍 Trader Clustering Bonus
Applied clustering to identify trader archetypes.

### 📊 Streamlit Dashboard Bonus
Created an interactive dashboard for exploration.

---

## 📁 Project Structure

```text
hyperliquid-trader-sentiment-analysis/
│── data/
│   ├── fear_greed_index.csv
│   └── historical_data.csv
│
│── notebooks/
│   └── analysis.ipynb
│
│── outputs/
│   ├── avg_pnl_by_sentiment.png
│   ├── winrate_by_sentiment.png
│   ├── segment_profitability.png
│   ├── dashboard.png
│
│── app.py
│── requirements.txt
│── README.md
```

---

## ⚙️ Tech Stack

| Component        | Technology                 |
| ---------------- | -------------------------- |
| Language         | Python                     |
| Analysis         | Pandas, NumPy              |
| Visualization    | Matplotlib, Seaborn        |
| Machine Learning | Scikit-learn               |
| Dashboard        | Streamlit                  |
| Environment      | Jupyter Notebook / VS Code |

---

## 🛠 Setup Instructions

### Clone Repository

```bash
git clone https://github.com/yourusername/hyperliquid-trader-sentiment-analysis.git
cd hyperliquid-trader-sentiment-analysis
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### ▶️ Run Notebook

```bash
jupyter notebook notebooks/analysis.ipynb
```

### ▶️ Run Dashboard

```bash
streamlit run app.py
```

---

## 📍 Methodology

### 1. Data Preparation

- Loaded both datasets
- Checked dataset dimensions (rows and columns)
- Verified missing values
- Removed duplicate records
- Reviewed column data types

### 2. Date Alignment

- Converted sentiment dataset dates into datetime format
- Converted trade timestamps into datetime format
- Extracted daily dates from timestamps
- Merged trader activity with sentiment labels using date

### 3. Feature Engineering

Created analytical features such as:

- **Win Trade Flag** → Whether trade Closed PnL > 0  
- **Long / Short Indicator** → Buy = Long, Sell = Short  
- **Daily Total PnL**
- **Average Trade Size**
- **Trade Count**
- **Win Rate**
- **Long Ratio**

### 4. Exploratory Data Analysis

Analyzed:

- Closed PnL distribution
- Trade size distribution
- Buy vs Sell activity
- Daily trading behavior
- Outlier impact on profitability

### 5. Sentiment vs Performance Analysis

Compared trader metrics across:

- Extreme Fear
- Fear
- Neutral
- Greed
- Extreme Greed

Metrics analyzed:

- Average PnL
- Total PnL
- Win Rate
- Trade Frequency
- Position Size
- Long Bias

### 6. Trader Segmentation

Segmented traders into groups such as:

- Large Traders
- Small Traders

Based on average trade size and behavior.

Compared profitability and consistency across segments.

### 7. Predictive Modeling

Built a machine learning classification model to predict trader profitability using:

- Sentiment classification
- Trade size
- Trade direction
- Behavior features

Algorithms used:

- Random Forest Classifier

### 8. Trader Clustering

Used unsupervised learning to identify behavioral trader archetypes.

Methods:

- StandardScaler
- KMeans Clustering

Example clusters:

- Consistent Small Traders
- Aggressive Large Traders
- High Frequency Speculators

### 9. Interactive Dashboard

Built a Streamlit dashboard featuring:

- KPI cards
- Coin filter dropdown
- PnL charts
- Buy/Sell charts
- Data table exploration

---

## 📊 Output Visualizations

### Average PnL by Sentiment

<img width="575" height="530" alt="Average PnL by Sentiment Output" src="https://github.com/user-attachments/assets/47544c30-bdf8-430b-8cb2-c49c3f9bbb3f" />

---

### Win Rate by Sentiment

<img width="571" height="530" alt="Win Rate by Sentiment Output" src="https://github.com/user-attachments/assets/ecf3a475-9378-44ca-b3a0-2c2c22cad748" />

---

### Segment Profitability

<img width="575" height="460" alt="Segment Profitability by Sentiment Output" src="https://github.com/user-attachments/assets/1f410f28-9a86-4f55-9a28-784c8b13b2d1" />

---

### Dashboard Preview

<img width="944" height="488" alt="Trader Performance Dashboard " src="https://github.com/user-attachments/assets/93b986d4-c1a2-450e-9cf1-10221eeba35d" />

---

## 📈 Key Insights

### Insight 1

Greed periods showed higher trade frequency, indicating stronger market participation.

### Insight 2

Extreme sentiment phases created unstable profitability with larger gains and losses.

### Insight 3

Smaller traders appeared more consistent than aggressive large traders.

### Insight 4

Trader behavior shifts noticeably with sentiment, especially in position sizing and directional bias.

---

## 💡 Strategy Recommendations

### 1. Reduce Risk During Fear

Use lower leverage and smaller position sizes during Fear / Extreme Fear periods.

### 2. Avoid Overtrading During Greed

Use tighter stop-losses and controlled entries during Greed phases.

### 3. Dynamic Position Sizing

Scale trade size according to sentiment intensity.

### 4. Prioritize Consistency

Stable low-risk trading strategies may outperform aggressive strategies over time.

---

## 🤖 Bonus Features

## Predictive Model

Used sentiment + behavior features to predict trader profitability.

## Trader Clustering

Identified trader archetypes using KMeans.

## Streamlit Dashboard

Interactive UI with KPI cards, filters, charts, and tables.

---

## 🔮 Future Improvements

- Real-time sentiment integration
- Advanced forecasting models
- Online dashboard deployment
- Portfolio analytics
- Deep learning trader behavior models

---

## For Contributing
If you want to contribute to this project, please follow these steps:
- `Fork` the repository.
- Create a new branch `(git checkout -b feature/your-feature-name)`.
- Make your changes and commit them `(git commit -m 'Add some feature')`.
- Push to the branch `(git push origin feature/your-feature-name)`.
- Open a pull request.

---

## Project Maintainer
**Github:** [Swedeshna Mishra](https://github.com/SwedeshnaMishra)
