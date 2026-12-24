import streamlit as st
import pandas as pd
import plotly.express as px

# =====================================
# PAGE SETTINGS
# =====================================

st.set_page_config(
    page_title="Viusha360 Lead Explorer",
    page_icon="📊",
    layout="wide"
)

# =====================================
# CUSTOM CSS
# =====================================

st.markdown("""
<style>

/* Main Background */
.stApp {
    background-color: #F4F7FB;
}

/* Main Content */
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1450px;
}

/* Main Title */
.title {
    color: #123B75;
    font-size: 32px;
    font-weight: 800;
    letter-spacing: 1px;
    padding: 20px;
    margin-bottom: 5px;
}

/* Headings */
h1, h2, h3 {
    color: #123B75 !important;
    font-weight: 700 !important;
}

/* Normal Text */
.stApp p {
    color: #344563;
}

/* =====================================
   SIDEBAR
===================================== */

[data-testid="stSidebar"] {
    background-color: #123B75;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3,
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] span {
    color: #FFFFFF !important;
}

/* =====================================
   DROPDOWN - BLACK SELECTED TEXT
===================================== */

/* Dropdown box */
div[data-baseweb="select"] > div {
    background-color: #DCEBFA !important;
    border: 1px solid #20A4A0 !important;
    border-radius: 8px !important;
    min-height: 42px;
}

/* Selected value */
div[data-baseweb="select"] [data-testid="stMarkdownContainer"],
div[data-baseweb="select"] span,
div[data-baseweb="select"] input,
div[data-baseweb="select"] div[class*="singleValue"],
div[data-baseweb="select"] div[class*="placeholder"] {
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
}

/* Dropdown arrow */
div[data-baseweb="select"] svg {
    fill: #000000 !important;
}

/* Dropdown menu */
div[data-baseweb="popover"] {
    background-color: #FFFFFF !important;
}

div[role="listbox"] {
    background-color: #FFFFFF !important;
}

/* Dropdown options */
div[role="option"] {
    background-color: #FFFFFF !important;
    color: #000000 !important;
}

div[role="option"] * {
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
}

/* Hover option */
div[role="option"]:hover {
    background-color: #DCEBFA !important;
}

/* =====================================
   SUMMARY CARDS
===================================== */

.card {
    background-color: #FFFFFF;
    padding: 22px;
    border-radius: 12px;
    border: 1px solid #E2E8F0;
    border-left: 5px solid #20A4A0;
    box-shadow: 0 4px 12px rgba(18, 59, 117, 0.07);
    min-height: 105px;
}

.card-label {
    color: #64748B;
    font-size: 14px;
    font-weight: 600;
    margin-bottom: 10px;
}

.card-value {
    color: #123B75;
    font-size: 29px;
    font-weight: 800;
}

/* =====================================
   BUTTONS
===================================== */

.stButton button {
    background-color: #123B75 !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 8px !important;
    font-weight: 600;
}

.stButton button:hover {
    background-color: #20A4A0 !important;
    color: #FFFFFF !important;
}

/* Download Button */
.stDownloadButton button {
    background-color: #20A4A0 !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 8px !important;
    padding: 10px 22px;
    font-weight: 600;
}

.stDownloadButton button:hover {
    background-color: #167D83 !important;
    color: #FFFFFF !important;
}

/* =====================================
   SEARCH INPUT
===================================== */

.stTextInput input {
    background-color: #FFFFFF !important;
    color: #000000 !important;
    border: 1px solid #CBD5E1 !important;
    border-radius: 8px !important;
}

/* =====================================
   SLIDER
===================================== */

.stSlider {
    color: #20A4A0 !important;
}

/* =====================================
   DATA TABLE
===================================== */

[data-testid="stDataFrame"] {
    background-color: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 10px;
}

/* =====================================
   CHARTS
===================================== */

[data-testid="stPlotlyChart"] {
    background-color: #FFFFFF;
    padding: 12px;
    border: 1px solid #E2E8F0;
    border-radius: 12px;
}

/* Divider */
hr {
    border-color: #DCE5EF !important;
}

</style>
""", unsafe_allow_html=True)


# =====================================
# LOAD DATASET
# =====================================

@st.cache_data
def load_data():
    return pd.read_csv("Coaching_Lead_Scoring.csv")

df = load_data()

# Convert Lead Score into numeric
df["Lead_Score"] = pd.to_numeric(
    df["Lead_Score"], errors="coerce"
).fillna(0)


# =====================================
# HEADER
# =====================================

st.markdown(
    '<div class="title">🔷 VIUSHA360 LEAD EXPLORER</div>',
    unsafe_allow_html=True
)

st.caption(
    "India Coaching Institute Lead Management Dashboard"
)

st.divider()


# =====================================
# SIDEBAR
# =====================================

st.sidebar.title("🔷 VIUSHA360")
st.sidebar.markdown("---")
st.sidebar.subheader("Dashboard Filters")

# City Filter
city = st.sidebar.selectbox(
    "Select City",
    ["All"] + sorted(df["City"].dropna().astype(str).unique().tolist())
)

# Category Filter
category = st.sidebar.selectbox(
    "Select Coaching Category",
    ["All"] + sorted(df["Category"].dropna().astype(str).unique().tolist())
)

# Tier Filter
tier = st.sidebar.selectbox(
    "Select Tier",
    ["All"] + sorted(df["Tier"].dropna().astype(str).unique().tolist())
)

# Lead Score Filter
score = st.sidebar.slider(
    "Minimum Lead Score",
    min_value=0,
    max_value=100,
    value=0
)


# =====================================
# APPLY FILTERS
# =====================================

filtered = df.copy()

if city != "All":
    filtered = filtered[filtered["City"] == city]

if category != "All":
    filtered = filtered[filtered["Category"] == category]

if tier != "All":
    filtered = filtered[filtered["Tier"] == tier]

filtered = filtered[filtered["Lead_Score"] >= score]


# =====================================
# DASHBOARD OVERVIEW
# =====================================

st.subheader("📊 Dashboard Overview")

total = len(filtered)

high = len(
    filtered[filtered["Lead_Score"] >= 70]
)

average = (
    filtered["Lead_Score"].mean()
    if total > 0 else 0
)

cities = filtered["City"].nunique()

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.markdown(f"""
    <div class="card">
        <div class="card-label">TOTAL LEADS</div>
        <div class="card-value">{total}</div>
    </div>
    """, unsafe_allow_html=True)

with c2:
    st.markdown(f"""
    <div class="card">
        <div class="card-label">HIGH VALUE LEADS</div>
        <div class="card-value">{high}</div>
    </div>
    """, unsafe_allow_html=True)

with c3:
    st.markdown(f"""
    <div class="card">
        <div class="card-label">AVERAGE LEAD SCORE</div>
        <div class="card-value">{average:.1f}</div>
    </div>
    """, unsafe_allow_html=True)

with c4:
    st.markdown(f"""
    <div class="card">
        <div class="card-label">CITIES COVERED</div>
        <div class="card-value">{cities}</div>
    </div>
    """, unsafe_allow_html=True)


st.divider()


# =====================================
# LEAD ANALYTICS
# =====================================

st.subheader("📈 Lead Analytics")

col1, col2 = st.columns(2)

with col1:

    st.write("**Leads by City**")

    city_data = (
        filtered["City"]
        .value_counts()
        .reset_index()
    )

    city_data.columns = ["City", "Leads"]

    if not city_data.empty:

        fig = px.bar(
            city_data,
            x="City",
            y="Leads",
            color="Leads",
            color_continuous_scale=[
                "#DCEBFA",
                "#20A4A0",
                "#123B75"
            ],
            template="plotly_white"
        )

        fig.update_layout(
            plot_bgcolor="white",
            paper_bgcolor="white",
            font_color="#123B75",
            margin=dict(l=20, r=20, t=30, b=20)
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    else:
        st.info("No data available.")


with col2:

    st.write("**Lead Distribution by Tier**")

    tier_data = (
        filtered["Tier"]
        .value_counts()
        .reset_index()
    )

    tier_data.columns = ["Tier", "Leads"]

    if not tier_data.empty:

        fig = px.pie(
            tier_data,
            names="Tier",
            values="Leads",
            hole=0.45,
            color_discrete_sequence=[
                "#123B75",
                "#20A4A0",
                "#8CB8E8"
            ],
            template="plotly_white"
        )

        fig.update_layout(
            paper_bgcolor="white",
            font_color="#123B75",
            margin=dict(l=20, r=20, t=30, b=20)
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    else:
        st.info("No data available.")


st.divider()


# =====================================
# COACHING LEADS TABLE
# =====================================

st.subheader("📋 Coaching Institute Leads")

search = st.text_input(
    "🔍 Search Coaching Name or City",
    placeholder="Enter coaching name or city..."
)

if search:

    filtered = filtered[
        filtered["Coaching_Name"].astype(str).str.contains(
            search,
            case=False,
            na=False
        )
        |
        filtered["City"].astype(str).str.contains(
            search,
            case=False,
            na=False
        )
    ]

st.write("Filtered Leads:", len(filtered))

st.dataframe(
    filtered,
    use_container_width=True,
    hide_index=True
)


# =====================================
# TELECALLING CALL-SHEET DOWNLOAD
# =====================================

st.divider()

st.subheader("📥 Download Telecalling Call-Sheet")

call_columns = [
    "Coaching_Name",
    "City",
    "Phone_Number",
    "Tier",
    "Lead_Score"
]

call_columns = [
    col for col in call_columns
    if col in filtered.columns
]

call_sheet = filtered[call_columns]

st.download_button(
    label="📥 Download Telecalling Call-Sheet",
    data=call_sheet.to_csv(index=False).encode("utf-8"),
    file_name="Viusha360_Telecalling_Call_Sheet.csv",
    mime="text/csv"
)


# =====================================
# FOOTER
# =====================================

st.divider()

st.caption(
    "© Viusha360 | Lead Intelligence Dashboard"
)