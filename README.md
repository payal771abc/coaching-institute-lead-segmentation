# Viusha360: AI-Powered B2B Lead Scoring & Market Segmentation Platform

![Python](https://shields.io)
![Scikit-Learn](https://shields.io)
![Streamlit](https://shields.io)
![Plotly](https://shields.io)
![Status](https://shields.io)

**Viusha360** is an end-to-end B2B lead intelligence pipeline and interactive analytics platform built to cleanse, enrich, score, and segment **3,882+ coaching institute records across 20+ Indian cities**. By combining regex-driven contact sanitization, multi-factor heuristic lead scoring, and unsupervised K-Means clustering with a custom Streamlit BI interface, Viusha360 transforms raw directory scrapes into prioritized, callable sales pipelines.

---

## System Architecture & Data Pipeline

```mermaid
flowchart LR
    A[Raw Dataset<br/>3,882 Records] --> B[Data Sanitization<br/>Null Handling & Regex Mobile Validation]
    B --> C[Feature Engineering<br/>Digital Maturity Index & Student Scale]
    C --> D[Feature Scaling<br/>Z-Score Standardization]
    D --> E[Unsupervised ML<br/>K-Means Clustering k=3]
    C --> F[Heuristic Scoring<br/>Weighted Lead Score 0-100 & Tiers]
    E & F --> G[(Coaching_Lead_Scoring.csv)]
    G --> H[Viusha360 Streamlit Explorer<br/>KPIs, Visual Analytics & Call-Sheet Export]
```

---

## Methodology & Quantitative Formulation

### 1. Data Sanitization & Contact Validation
* **Schema & Null Standardization:** Imputes missing categorical attributes (`Address`, `Pincode`, `Phone Number`, `Website`) with explicit `"Not Available"` tokens to preserve record completeness (`N = 3,882`) without inducing type conflicts.
* **Regex Mobile Extraction:** Normalizes heterogeneous contact strings (`+91`, spaces, hyphens, landlines) via `\D` stripping and validates 10-digit Indian mobile numbers matching `^[6-9]\d{9}$`.
* **Binary Digital Signal (`Has_Website`):** Encodes verified domain/social presence into a binary indicator (1 if available, 0 otherwise).

### 2. Feature Engineering & Heuristic Scoring Model
To quantify prospect quality and digital readiness, two composite indices are engineered:

* **Digital Maturity Index (\(\text{DMI} \in [0, 100]\)):**
  \[\text{DMI} = 30 \cdot \text{Has\_Website} + 30 \cdot \left(\frac{\text{Rating}}{5}\right) + 40 \cdot \left(\frac{\min(\text{Review Count}, 500)}{500}\right)\]

* **Composite Lead Score (\(\text{LS} \in [0, 100]\)):**
  \[\text{LS} = 30 \cdot \left(\frac{\text{Rating}}{5}\right) + 30 \cdot \left(\frac{\min(\text{Review Count}, 500)}{500}\right) + 20 \cdot \text{Has\_Website} + 20 \cdot \left(\frac{\text{DMI}}{100}\right)\]

* **Business Tier & Capacity Segmentation:**
  * **Priority Tiers:** `Tier 1 - High Value` (≥ 300 reviews), `Tier 2 - Volume Target` (50--299 reviews), and `Tier 3 - Budget` (< 50 reviews).
  * **Estimated Student Scale:** Maps engagement volume into operational capacity brackets (`Small`, `Medium`, `Large`, `Very Large`).

### 3. Unsupervised Market Segmentation (K-Means)
* **Standardization:** Applies `StandardScaler` (μ = 0, σ = 1) across `Rating`, `Review Count`, and `Has_Website` to eliminate magnitude bias in Euclidean distance calculations.
* **Hyperparameter Validation:** Evaluates \(k \in [2, 7]\) using **Within-Cluster Sum of Squares (Inertia)** and **Mean Silhouette Coefficient**, confirming k = 3 as the optimal structural partition.

#### Empirical Cluster Centroids & Go-To-Market (GTM) Strategy

| Cluster ID | Persona Name | Mean Rating | Mean Reviews | Website Adoption | Recommended Sales Playbook |
| :---: | :--- | :---: | :---: | :---: | :--- |
| **Cluster 0** | **Established Digital Leaders** | `4.72` | `~250` | `100.0%` | Pitch enterprise EdTech SaaS, CRM automation, and paid acquisition scaling. |
| **Cluster 1** | **Unrated / Emerging Listings** | `0.06` | `~243` | `27.4%` | Low-touch nurture campaigns; offer starter reputation and listing management. |
| **Cluster 2** | **High-Rated Offline Prospects** | `4.79` | `~251` | `0.0%` | **Highest Conversion Opportunity:** Pitch web development, SEO, and digital onboarding. |

---

## Viusha360 Lead Explorer (`app.py`)

The interactive frontend is engineered with custom CSS styling and cached data pipelines (`@st.cache_data`) for sub-second filtering across thousands of leads:

* **Executive KPI Cards:** Dynamically aggregates **Total Leads**, **High-Value Leads** (LS ≥ 70), **Mean Lead Score**, and **Active Cities**.
* **Multi-Dimensional Filtering:** Sidebar controls for **City**, **Coaching Category** (NEET, JEE, IELTS, CBSE, Coaching Classes), **Priority Tier**, and **Minimum Lead Score** threshold.
* **Interactive BI Visuals:** Plotly Express horizontal/vertical city distribution charts and donut-style tier breakdowns.
* **Actionable Telecalling Export:** Real-time keyword search across institute names and cities with one-click export to `Viusha360_Telecalling_Call_Sheet.csv`.

---

## Repository Structure

```text
viusha360-b2b-lead-scoring/
├── data/
│   ├── Coaching_institute_Dataset.csv    # Raw scraped dataset (3,882 records, 9 features)
│   ├── Cleaned_Master_Leads.csv          # Post-sanitization & feature-engineered checkpoint
│   └── Coaching_Lead_Scoring.csv         # Production dataset with Tiers, Lead Scores & Clusters
├── notebooks/
│   └── Lead_Scoring_Clustering.ipynb     # EDA, Correlation Heatmap, Elbow/Silhouette & K-Means
├── app.py                                # Streamlit BI & Lead Explorer application
├── requirements.txt                      # Pinned Python dependencies
└── README.md                             # Technical documentation
```

---

## Installation & Local Execution

### 1. Clone the Repository
```bash
git clone https://github.com<your-username>/viusha360-b2b-lead-scoring.git
cd viusha360-b2b-lead-scoring
```

### 2. Create a Virtual Environment & Install Dependencies
```bash
python -m venv venv
source venv/bin/activate        # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Launch the Application
```bash
streamlit run app.py
```
The dashboard will be accessible at `http://localhost:8501`.

---

## Roadmap & Production Enhancements
* **API-Based Data Enrichment:** Integrate Google Places / SERP APIs to replace synthetic review count imputation with live review metrics.
* **Cluster & Callable Lead Filters:** Surface K-Means cluster personas and a `Valid Phone Only` toggle directly in the Streamlit sidebar.
* **Automated Scoring Pipeline:** Containerize the ETL and scoring workflow with Docker and schedule periodic refreshes.
