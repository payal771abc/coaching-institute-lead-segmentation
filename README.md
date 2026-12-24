# Viusha360: AI-Powered B2B Lead Scoring & Market Segmentation Platform

An end-to-end data science and business intelligence solution designed to clean, score, segment, and explore **3,882+ coaching institute leads across India**. The project combines a Python/Scikit-Learn machine learning pipeline with an interactive **Streamlit** dashboard for sales and telecalling teams.

---

## Project Overview

B2B sales teams targeting educational institutes often struggle with unorganized directories, invalid phone numbers, and a lack of lead prioritization. **Viusha360** solves this by:
1. **Cleaning & Standardizing Raw Lead Data:** Handles missing values, removes duplicates, and validates 10-digit Indian mobile numbers.
2. **Engineering Business Metrics:** Computes a `Digital_Maturity_Index`, `Estimated_Student_Scale`, priority `Tier`, and a weighted `Lead_Score` (0–100).
3. **Segmenting Markets with K-Means Clustering:** Groups institutes into 3 distinct customer personas validated via the Elbow Method and Silhouette Score.
4. **Providing an Interactive Lead Explorer:** Deploys a Streamlit web dashboard with multi-criteria filtering, visual analytics, and one-click telecalling call-sheet exports.

---

## Key Features

### 1. Data Preprocessing & Feature Engineering (`Notebook`)
* **Contact Validation:** Uses regular expressions (`re`) to extract and validate 10-digit Indian mobile numbers starting with `6`, `7`, `8`, or `9`.
* **Digital Maturity Index (0–100):** Evaluates online presence based on website ownership (`30%`), customer rating (`30%`), and review volume (`40%`).
* **Weighted Lead Score (0–100):** Ranks B2B prospects using `Rating` (`30%`), `Review Count` (`30%`), `Has_Website` (`20%`), and `Digital_Maturity_Index` (`20%`).
* **Tier & Scale Classification:** Categorizes institutes into `Tier 1 - High Value`, `Tier 2 - Volume Target`, and `Tier 3 - Budget`, alongside estimated student scale (`Small`, `Medium`, `Large`).

### 2. Unsupervised Market Segmentation (K-Means)
Using standardized features (`Rating`, `Review Count`, `Has_Website`), K-Means (k = 3) identifies three actionable segments:
* **Cluster 0 — Established Digital Leaders:** High ratings (`~4.72`) with `100%` website adoption. Ideal for advanced SaaS/CRM upsells.
* **Cluster 1 — Unrated / Low-Visibility Leads:** Unrated or new listings (`~0.06` rating) with low website presence (`~27%`).
* **Cluster 2 — High-Rated Offline Prospects:** Top-rated institutes (`~4.79`) with strong review volume (`~251`) but **no website** (`0%`)—prime targets for website development and digital onboarding.

### 3. Viusha360 Lead Explorer (`app.py`)
* **KPI Summary Cards:** Real-time tracking of Total Leads, High-Value Leads (`Lead_Score >= 70`), Average Lead Score, and Cities Covered.
* **Interactive Sidebar Filters:** Filter leads dynamically by **City**, **Coaching Category**, **Tier**, and **Minimum Lead Score**.
* **Visual Analytics:** Interactive Plotly bar charts (Leads by City) and donut charts (Distribution by Tier).
* **Telecalling Call-Sheet Export:** Search leads by name or city and download filtered call lists directly as a CSV (`Viusha360_Telecalling_Call_Sheet.csv`).

---

## Tech Stack

* **Programming Language:** Python 3.9+
* **Data Manipulation & Analysis:** Pandas, NumPy, Regex (`re`)
* **Machine Learning:** Scikit-Learn (`StandardScaler`, `KMeans`, `silhouette_score`)
* **Data Visualization:** Matplotlib, Seaborn, Plotly Express
* **Web Dashboard:** Streamlit

---

## Repository Structure

```text
viusha360-b2b-lead-scoring/
├── Coaching_institute_Dataset.csv      # Raw dataset (3,882 records)
├── Cleaned_Master_Leads.csv            # Cleaned & feature-engineered checkpoint
├── Coaching_Lead_Scoring.csv           # Final scored & clustered dataset
├── Lead_Scoring_Clustering.ipynb       # Jupyter/Colab ML & EDA notebook
├── app.py                              # Viusha360 Streamlit dashboard application
├── requirements.txt                    # Python dependencies
└── README.md                           # Project documentation
```

---

## Getting Started

### 1. Clone the Repository
```bash
git clone https://github.com<your-username>/viusha360-b2b-lead-scoring.git
cd viusha360-b2b-lead-scoring
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

*(Or install the core packages directly)*:
```bash
pip install pandas numpy scikit-learn matplotlib seaborn plotly streamlit
```

### 3. Run the Streamlit Dashboard
Ensure `Coaching_Lead_Scoring.csv` is in the project root directory, then run:
```bash
streamlit run app.py
```

---

## Future Improvements
* Integrate real-time Google Places API enrichment to replace synthetic review count imputation.
* Add K-Means cluster filters and valid phone-number toggles directly in the Streamlit sidebar.
* Deploy the dashboard to Streamlit Community Cloud for live team access.
