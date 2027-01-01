
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path

# =========================================================
# 1. PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Amazon India | Revenue Intelligence",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================================================
# 2. PREMIUM CUSTOM CSS
# =========================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background:
        radial-gradient(ellipse at top left, #172D49 0%, transparent 38%),
        linear-gradient(135deg, #080F1D, #0D1728 60%, #101D30);
    color: #F1F5F9;
}

.block-container {
    max-width: 1500px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #101C30, #0A1424);
    border-right: 1px solid #263B55;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #FFFFFF;
}

h1 {
    color: #FFFFFF;
    font-size: 36px !important;
    font-weight: 800 !important;
    letter-spacing: -1px;
}

h2 {
    color: #F1F5F9;
    font-size: 25px !important;
    font-weight: 700 !important;
}

h3 {
    color: #DCE8F5;
    font-weight: 700 !important;
}

p, label {
    color: #B8C7D9;
}

[data-testid="stMetric"] {
    background: linear-gradient(145deg, #1A304B, #111F33);
    border: 1px solid #31506D;
    border-radius: 16px;
    padding: 22px 20px;
    min-height: 125px;
    box-shadow: 0 8px 24px rgba(0,0,0,0.25);
    transition: all 0.25s ease;
}

[data-testid="stMetric"]:hover {
    border-color: #06B6D4;
    transform: translateY(-4px);
    box-shadow: 0 12px 30px rgba(6,182,212,0.14);
}

[data-testid="stMetricLabel"] {
    color: #AFC3D8 !important;
    font-size: 13px !important;
    font-weight: 600 !important;
}

[data-testid="stMetricValue"] {
    color: #FFFFFF !important;
    font-size: 26px !important;
    font-weight: 800 !important;
}

[data-testid="stPlotlyChart"] {
    background: rgba(20, 35, 55, 0.55);
    border: 1px solid #263E59;
    border-radius: 14px;
    padding: 8px;
}

[data-testid="stDataFrame"] {
    border: 1px solid #29425E;
    border-radius: 12px;
}

.stButton > button {
    background: linear-gradient(90deg, #0891B2, #0D9488);
    color: white;
    border: none;
    border-radius: 9px;
    font-weight: 700;
}

.stButton > button:hover {
    background: linear-gradient(90deg, #0E7490, #0F766E);
    color: white;
    border: 1px solid #22D3EE;
}

hr {
    border-color: #29425E;
    margin-top: 25px;
    margin-bottom: 25px;
}

.subtitle {
    color: #91A9C2;
    font-size: 15px;
}

.section-note {
    color: #91A9C2;
    font-size: 13px;
    margin-top: -12px;
}

.footer {
    text-align: center;
    color: #8198B2;
    padding: 25px 0;
    border-top: 1px solid #263B55;
    margin-top: 30px;
}

/* REMOVE WHITE TOP HEADER */

[data-testid="stHeader"] {
    background: transparent !important;
    height: 0px !important;
}

/* REMOVE HEADER TOOLBAR BACKGROUND */

[data-testid="stToolbar"] {
    background: transparent !important;
}

/* MATCH APP BACKGROUND */

.stAppHeader {
    background: transparent !important;
}

/* REMOVE EXTRA TOP SPACE */

.block-container {
    padding-top: 1.5rem !important;
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# 3. LOAD DATA
# =========================================================

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = (
    BASE_DIR
    / "data"
    / "processed"
    / "amazon_sales_features_standardized.csv"
)


@st.cache_data
def load_data(path):

    data = pd.read_csv(path, low_memory=False)

    data["date"] = pd.to_datetime(
        data["date"], errors="coerce"
    )

    data["amount"] = pd.to_numeric(
        data["amount"], errors="coerce"
    )

    data["qty"] = pd.to_numeric(
        data["qty"], errors="coerce"
    )

    data["ship_state"] = (
        data["ship_state"].fillna("Unknown").astype(str)
    )

    data["is_cancelled"] = (
        data["status"].astype(str).str.strip().str.lower()
        == "cancelled"
    ).astype(int)

    data["cancelled_order_value"] = pd.to_numeric(
        data["cancelled_order_value"], errors="coerce"
    ).fillna(0)

    return data


try:
    df = load_data(DATA_PATH)

except Exception as e:
    st.error(f"Dataset load nahi ho paya: {e}")
    st.stop()


# =========================================================
# 4. COMMON CHART THEME
# =========================================================

def style_chart(fig, height=390):

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(
            family="Inter",
            color="#DCE8F5",
            size=12
        ),
        title=dict(
            font=dict(size=17, color="#FFFFFF"),
            x=0.02
        ),
        height=height,
        margin=dict(l=20, r=20, t=65, b=35),
        hoverlabel=dict(
            bgcolor="#172B43",
            font_color="#FFFFFF"
        ),
        xaxis=dict(
            showgrid=False,
            zeroline=False
        ),
        yaxis=dict(
            gridcolor="#263B55",
            zeroline=False
        )
    )

    return fig


# =========================================================
# 5. HEADER
# =========================================================

st.markdown(
    '<p class="subtitle">BUSINESS INTELLIGENCE / E-COMMERCE ANALYTICS</p>',
    unsafe_allow_html=True
)

st.title("📊 Amazon India")

st.subheader(
    "Revenue Leakage & Order Cancellation Intelligence"
)

st.markdown(
    '<p class="subtitle">Interactive Business Analytics Dashboard | March – June 2022</p>',
    unsafe_allow_html=True
)

st.divider()


# =========================================================
# 6. SIDEBAR FILTERS
# =========================================================

st.sidebar.title("🎛️ Control Center")
st.sidebar.caption("Customize your analysis using filters.")

min_date = df["date"].min().date()
max_date = df["date"].max().date()

date_range = st.sidebar.date_input(
    "📅 Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

if isinstance(date_range, (tuple, list)) and len(date_range) == 2:
    start_date, end_date = date_range
else:
    start_date = date_range
    end_date = date_range

states = sorted(df["ship_state"].unique())

categories = sorted(
    df["category"].dropna().astype(str).unique()
)

fulfilments = sorted(
    df["fulfilment"].dropna().astype(str).unique()
)

selected_states = st.sidebar.multiselect(
    "📍 Select State",
    options=states,
    default=states
)

selected_categories = st.sidebar.multiselect(
    "🛍️ Select Category",
    options=categories,
    default=categories
)

selected_fulfilments = st.sidebar.multiselect(
    "🚚 Select Fulfilment",
    options=fulfilments,
    default=fulfilments
)

st.sidebar.divider()

st.sidebar.caption(
    "Amazon India Revenue Intelligence"
)

st.sidebar.caption(
    "Built with Python, Pandas, Plotly & Streamlit"
)


# =========================================================
# 7. APPLY FILTERS
# =========================================================

filtered_df = df[
    (df["date"].dt.date >= start_date)
    & (df["date"].dt.date <= end_date)
    & (df["ship_state"].isin(selected_states))
    & (df["category"].astype(str).isin(selected_categories))
    & (df["fulfilment"].astype(str).isin(selected_fulfilments))
].copy()

if filtered_df.empty:

    st.warning(
        "No data available for the selected filters. "
        "Please change your filter selections."
    )

    st.stop()


# =========================================================
# 8. EXECUTIVE OVERVIEW
# =========================================================

st.header("Executive Overview")

st.markdown(
    '<p class="section-note">Key business performance indicators</p>',
    unsafe_allow_html=True
)

order_level = filtered_df.groupby(
    "order_id",
    as_index=False
).agg(
    order_status=("status", "first")
)

total_orders = filtered_df["order_id"].nunique()

cancelled_orders = (
    order_level["order_status"].astype(str).str.strip().str.lower()
    == "cancelled"
).sum()

cancellation_rate = (
    cancelled_orders / total_orders * 100
    if total_orders else 0
)

cancelled_records = int(
    filtered_df["is_cancelled"].sum()
)

observed_cancelled_value = (
    filtered_df["cancelled_order_value"].sum()
)

total_available_value = filtered_df["amount"].sum()

k1, k2, k3, k4 = st.columns(4)

k1.metric(
    "Total Orders",
    f"{total_orders:,}"
)

k2.metric(
    "Order Cancellation Rate",
    f"{cancellation_rate:.2f}%"
)

k3.metric(
    "Cancelled Records",
    f"{cancelled_records:,}"
)

k4.metric(
    "Observed Cancelled Order Value",
    f"₹{observed_cancelled_value:,.0f}"
)

st.caption(
    "Note: Observed cancelled order value uses available Amount values only. "
    "It does not represent confirmed refunds or profit loss."
)

st.divider()


# =========================================================
# 9. MONTHLY PERFORMANCE
# =========================================================

st.header("📈 Monthly Performance")

st.markdown(
    '<p class="section-note">Track available order value and cancellation trends over time.</p>',
    unsafe_allow_html=True
)

monthly = filtered_df.groupby(
    ["year", "month_number", "month_name"],
    as_index=False
).agg(
    available_order_value=("amount", "sum"),
    total_orders=("order_id", "nunique"),
    cancelled_records=("is_cancelled", "sum"),
    cancelled_value=("cancelled_order_value", "sum")
)

monthly = monthly.sort_values(
    ["year", "month_number"]
)

monthly["month_label"] = (
    monthly["month_name"]
    + " "
    + monthly["year"].astype(str)
)

m1, m2 = st.columns(2)

with m1:

    fig_monthly = px.bar(
        monthly,
        x="month_label",
        y="available_order_value",
        text_auto=".2s",
        title="Monthly Available Order Value",
        color="available_order_value",
        color_continuous_scale=[
            "#164E63",
            "#06B6D4",
            "#F59E0B"
        ],
        labels={
            "month_label": "Month",
            "available_order_value": "Available Order Value (₹)"
        }
    )

    fig_monthly.update_layout(
        coloraxis_showscale=False
    )

    style_chart(fig_monthly)

    st.plotly_chart(
        fig_monthly,
        use_container_width=True
    )

with m2:

    fig_cancel_month = px.line(
        monthly,
        x="month_label",
        y="cancelled_records",
        markers=True,
        title="Monthly Cancelled Records",
        labels={
            "month_label": "Month",
            "cancelled_records": "Cancelled Records"
        }
    )

    fig_cancel_month.update_traces(
        line=dict(color="#F59E0B", width=3),
        marker=dict(
            size=10,
            color="#06B6D4",
            line=dict(width=2, color="#FFFFFF")
        )
    )

    style_chart(fig_cancel_month)

    st.plotly_chart(
        fig_cancel_month,
        use_container_width=True
    )

st.divider()


# =========================================================
# 10. CATEGORY INTELLIGENCE
# =========================================================

st.header("🛍️ Category Intelligence")

st.markdown(
    '<p class="section-note">Compare product category value and cancellation behaviour.</p>',
    unsafe_allow_html=True
)

category_data = filtered_df.groupby(
    "category",
    as_index=False
).agg(
    available_order_value=("amount", "sum"),
    total_records=("order_id", "size"),
    total_orders=("order_id", "nunique"),
    cancelled_records=("is_cancelled", "sum"),
    cancelled_value=("cancelled_order_value", "sum")
)

category_data["cancellation_rate"] = (
    category_data["cancelled_records"]
    / category_data["total_records"].replace(0, pd.NA)
    * 100
).fillna(0)

category_data = category_data.sort_values(
    "available_order_value",
    ascending=False
)

c1, c2 = st.columns(2)

with c1:

    fig_category = px.bar(
        category_data,
        x="available_order_value",
        y="category",
        orientation="h",
        title="Available Order Value by Category",
        color="available_order_value",
        color_continuous_scale=[
            "#155E75",
            "#06B6D4",
            "#F59E0B"
        ],
        labels={
            "available_order_value": "Available Order Value (₹)",
            "category": "Category"
        }
    )

    fig_category.update_layout(
        coloraxis_showscale=False,
        yaxis={"categoryorder": "total ascending"}
    )

    style_chart(fig_category)

    st.plotly_chart(
        fig_category,
        use_container_width=True
    )

with c2:

    fig_category_cancel = px.bar(
        category_data,
        x="category",
        y="cancellation_rate",
        title="Cancellation Rate by Category",
        color="cancellation_rate",
        color_continuous_scale=[
            "#0D9488",
            "#F59E0B",
            "#EF4444"
        ],
        labels={
            "category": "Category",
            "cancellation_rate": "Cancellation Rate (%)"
        }
    )

    fig_category_cancel.update_layout(
        coloraxis_showscale=False
    )

    style_chart(fig_category_cancel)

    st.plotly_chart(
        fig_category_cancel,
        use_container_width=True
    )

st.divider()


# =========================================================
# 11. REGIONAL INTELLIGENCE
# =========================================================

st.header("🌍 Regional Intelligence")

st.markdown(
    '<p class="section-note">Identify regions with higher cancellation activity. Minimum 100 records.</p>',
    unsafe_allow_html=True
)

state_data = filtered_df.groupby(
    "ship_state",
    as_index=False
).agg(
    total_records=("order_id", "size"),
    total_orders=("order_id", "nunique"),
    cancelled_records=("is_cancelled", "sum"),
    cancelled_value=("cancelled_order_value", "sum")
)

state_data = state_data[
    state_data["total_records"] >= 100
].copy()

state_data["cancellation_rate"] = (
    state_data["cancelled_records"]
    / state_data["total_records"]
    * 100
)

state_data = state_data.sort_values(
    "cancellation_rate",
    ascending=True
)

if not state_data.empty:

    fig_state = px.bar(
        state_data,
        x="cancellation_rate",
        y="ship_state",
        orientation="h",
        title="State-wise Cancellation Rate",
        color="cancellation_rate",
        color_continuous_scale=[
            "#0D9488",
            "#F59E0B",
            "#EF4444"
        ],
        hover_data=[
            "total_records",
            "cancelled_records",
            "cancelled_value"
        ],
        labels={
            "ship_state": "State",
            "cancellation_rate": "Cancellation Rate (%)",
            "total_records": "Total Records",
            "cancelled_records": "Cancelled Records",
            "cancelled_value": "Observed Cancelled Value"
        }
    )

    fig_state.update_layout(
        coloraxis_showscale=False
    )

    style_chart(
        fig_state,
        height=max(420, len(state_data) * 25)
    )

    st.plotly_chart(
        fig_state,
        use_container_width=True
    )

else:

    st.info(
        "No state has at least 100 records under the selected filters."
    )

st.divider()


# =========================================================
# 12. FULFILMENT ANALYSIS
# =========================================================

st.header("🚚 Fulfilment Analysis")

st.markdown(
    '<p class="section-note">Compare Amazon and Merchant fulfilment performance.</p>',
    unsafe_allow_html=True
)

fulfilment_data = filtered_df.groupby(
    "fulfilment",
    as_index=False
).agg(
    total_records=("order_id", "size"),
    total_orders=("order_id", "nunique"),
    cancelled_records=("is_cancelled", "sum"),
    available_order_value=("amount", "sum"),
    cancelled_value=("cancelled_order_value", "sum")
)

fulfilment_data["cancellation_rate"] = (
    fulfilment_data["cancelled_records"]
    / fulfilment_data["total_records"].replace(0, pd.NA)
    * 100
).fillna(0)

f1, f2 = st.columns(2)

with f1:

    fig_fulfilment = px.bar(
        fulfilment_data,
        x="fulfilment",
        y="available_order_value",
        title="Available Order Value by Fulfilment",
        color="fulfilment",
        color_discrete_sequence=[
            "#06B6D4",
            "#F59E0B"
        ],
        labels={
            "fulfilment": "Fulfilment",
            "available_order_value": "Available Order Value (₹)"
        }
    )

    fig_fulfilment.update_layout(
        showlegend=False
    )

    style_chart(fig_fulfilment)

    st.plotly_chart(
        fig_fulfilment,
        use_container_width=True
    )

with f2:

    fig_fulfilment_cancel = px.bar(
        fulfilment_data,
        x="fulfilment",
        y="cancellation_rate",
        title="Cancellation Rate by Fulfilment",
        color="fulfilment",
        color_discrete_sequence=[
            "#06B6D4",
            "#F59E0B"
        ],
        labels={
            "fulfilment": "Fulfilment",
            "cancellation_rate": "Cancellation Rate (%)"
        }
    )

    fig_fulfilment_cancel.update_layout(
        showlegend=False
    )

    style_chart(fig_fulfilment_cancel)

    st.plotly_chart(
        fig_fulfilment_cancel,
        use_container_width=True
    )

st.divider()


# =========================================================
# 13. BUSINESS INSIGHTS
# =========================================================

st.header("💡 Business Insights")

st.markdown(
    '<p class="section-note">Key observations generated from the currently selected data.</p>',
    unsafe_allow_html=True
)

i1, i2 = st.columns(2)

with i1:

    if not category_data.empty:

        top_category = category_data.iloc[0]

        st.markdown(
            f"""
            <div style="
                background:linear-gradient(135deg,#19344D,#13243A);
                border:1px solid #31516E;
                border-left:4px solid #06B6D4;
                border-radius:12px;
                padding:20px;
                margin-bottom:15px;
            ">
                <h4 style="color:#67E8F9;">🏆 Leading Category</h4>
                <h2 style="color:white;">{top_category['category']}</h2>
                <p>Highest available order value:
                ₹{top_category['available_order_value']:,.0f}</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    if not fulfilment_data.empty:

        top_fulfilment = fulfilment_data.sort_values(
            "cancellation_rate",
            ascending=True
        ).iloc[0]

        st.markdown(
            f"""
            <div style="
                background:linear-gradient(135deg,#19344D,#13243A);
                border:1px solid #31516E;
                border-left:4px solid #0D9488;
                border-radius:12px;
                padding:20px;
            ">
                <h4 style="color:#5EEAD4;">🚚 Lower Cancellation Rate</h4>
                <h2 style="color:white;">{top_fulfilment['fulfilment']}</h2>
                <p>Record-level cancellation rate:
                {top_fulfilment['cancellation_rate']:.2f}%</p>
            </div>
            """,
            unsafe_allow_html=True
        )

with i2:

    if not state_data.empty:

        highest_state = state_data.sort_values(
            "cancellation_rate",
            ascending=False
        ).iloc[0]

        st.markdown(
            f"""
            <div style="
                background:linear-gradient(135deg,#19344D,#13243A);
                border:1px solid #31516E;
                border-left:4px solid #F59E0B;
                border-radius:12px;
                padding:20px;
                margin-bottom:15px;
            ">
                <h4 style="color:#FCD34D;">⚠️ Highest Cancellation Rate</h4>
                <h2 style="color:white;">{highest_state['ship_state']}</h2>
                <p>Record-level cancellation rate:
                {highest_state['cancellation_rate']:.2f}%</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    if not category_data.empty:

        highest_cancel_category = category_data.sort_values(
            "cancellation_rate",
            ascending=False
        ).iloc[0]

        st.markdown(
            f"""
            <div style="
                background:linear-gradient(135deg,#19344D,#13243A);
                border:1px solid #31516E;
                border-left:4px solid #EF4444;
                border-radius:12px;
                padding:20px;
            ">
                <h4 style="color:#FCA5A5;">📦 Category to Monitor</h4>
                <h2 style="color:white;">{highest_cancel_category['category']}</h2>
                <p>Record-level cancellation rate:
                {highest_cancel_category['cancellation_rate']:.2f}%</p>
            </div>
            """,
            unsafe_allow_html=True
        )

st.caption(
    "Insights are descriptive observations, not proof of the causes of cancellations. "
    "Regional comparisons exclude groups with fewer than 100 records."
)

st.divider()


# =========================================================
# 14. DETAILED CATEGORY TABLE
# =========================================================

st.header("📋 Detailed Category Analysis")

display_category = category_data.copy()

display_category["available_order_value"] = (
    display_category["available_order_value"].round(2)
)

display_category["cancelled_value"] = (
    display_category["cancelled_value"].round(2)
)

display_category["cancellation_rate"] = (
    display_category["cancellation_rate"].round(2)
)

st.dataframe(
    display_category,
    use_container_width=True,
    hide_index=True,
    column_config={
        "category": "Category",
        "available_order_value": st.column_config.NumberColumn(
            "Available Order Value (₹)",
            format="₹%.2f"
        ),
        "total_records": "Total Records",
        "total_orders": "Unique Orders",
        "cancelled_records": "Cancelled Records",
        "cancelled_value": st.column_config.NumberColumn(
            "Observed Cancelled Value (₹)",
            format="₹%.2f"
        ),
        "cancellation_rate": st.column_config.NumberColumn(
            "Cancellation Rate",
            format="%.2f%%"
        )
    }
)

st.divider()


# =========================================================
# 15. FOOTER
# =========================================================

st.markdown("""
<div class="footer">
    <h3 style="color:#E2EAF4;">Amazon India | Revenue Intelligence</h3>
    <p>Built with Python • Pandas • Plotly • Streamlit</p>
    <p>Data Analysis Portfolio Project | 2026</p>
</div>
""", unsafe_allow_html=True)
