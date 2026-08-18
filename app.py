import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# ---------------------------------------------------------
# PAGE CONFIG
# ---------------------------------------------------------

st.set_page_config(
    page_title="Competitive Product Benchmarking",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------------------------------------------------
# CUSTOM CSS
# ---------------------------------------------------------

st.markdown("""
<style>

.main {
    background-color: #f7f9fc;
}

.block-container {
    padding-top: 1.5rem;
    padding-bottom: 2rem;
}

h1 {
    font-weight: 700;
}

.metric-card {
    background: white;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #e5e7eb;
    text-align: center;
}

.section-title {
    font-size: 22px;
    font-weight: 700;
    margin-top: 20px;
    margin-bottom: 10px;
}

</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------------
# LOAD DATA
# ---------------------------------------------------------

@st.cache_data
def load_data():
    return pd.read_csv("data/benchmarking_data.csv")


df = load_data()

# ---------------------------------------------------------
# HEADER
# ---------------------------------------------------------

st.title("📊 Competitive Product Benchmarking")
st.subheader("Gap Analysis & Product Strategy Dashboard")

st.markdown(
    """
    **Market → Competitors → Customer Needs → Product Gaps → Opportunities → Roadmap**
    
    An executive Product Management dashboard for competitive intelligence,
    feature benchmarking, pricing analysis and roadmap prioritization.
    """
)

st.divider()

# ---------------------------------------------------------
# SIDEBAR
# ---------------------------------------------------------

st.sidebar.title("🎛️ Dashboard Controls")

st.sidebar.markdown("### Filters")

competitors = sorted(
    df["Competitor Name"].unique()
)

selected_competitors = st.sidebar.multiselect(
    "Select Competitors",
    competitors,
    default=competitors
)

categories = sorted(
    df["Feature Category"].unique()
)

selected_categories = st.sidebar.multiselect(
    "Feature Category",
    categories,
    default=categories
)

priority_options = [
    "High",
    "Medium",
    "Low",
    "Monitor"
]

selected_priorities = st.sidebar.multiselect(
    "Priority",
    priority_options,
    default=priority_options
)

filtered_df = df[
    df["Competitor Name"].isin(selected_competitors)
    &
    df["Feature Category"].isin(selected_categories)
    &
    df["Priority Level"].isin(selected_priorities)
]

# ---------------------------------------------------------
# OUR PRODUCT DATA
# ---------------------------------------------------------

our_df = filtered_df[
    filtered_df["Product Name"] == "Our Product"
].copy()

# ---------------------------------------------------------
# KPI CALCULATIONS
# ---------------------------------------------------------

feature_coverage = (
    our_df["Our Product Availability"]
    .eq("Yes")
    .mean()
    * 100
)

benchmark_score = our_df[
    [
        "User Experience Score",
        "Performance Score",
        "Integration Score",
        "Customer Support Score",
        "AI Capability Score",
        "Security Score"
    ]
].mean().mean()

high_priority_gaps = (
    our_df["Priority Level"]
    .eq("High")
    .sum()
)

competitive_advantages = (
    our_df["Competitive Advantage Score"]
    .gt(0)
    .sum()
)

opportunity_score = (
    our_df["Opportunity Score"]
    .mean()
)

# ---------------------------------------------------------
# EXECUTIVE KPI CARDS
# ---------------------------------------------------------

st.markdown(
    '<div class="section-title">Executive Overview</div>',
    unsafe_allow_html=True
)

k1, k2, k3, k4, k5 = st.columns(5)

k1.metric(
    "Feature Coverage",
    f"{feature_coverage:.1f}%"
)

k2.metric(
    "Benchmark Score",
    f"{benchmark_score:.1f}/100"
)

k3.metric(
    "High-Priority Gaps",
    high_priority_gaps
)

k4.metric(
    "Competitive Advantages",
    competitive_advantages
)

k5.metric(
    "Opportunity Score",
    f"{opportunity_score:.1f}"
)

st.divider()

# ---------------------------------------------------------
# COMPETITOR SCORE
# ---------------------------------------------------------

st.markdown(
    '<div class="section-title">🏆 Competitive Benchmark</div>',
    unsafe_allow_html=True
)

benchmark = (
    filtered_df
    .groupby("Product Name")
    .agg(
        UX=("User Experience Score", "mean"),
        Performance=("Performance Score", "mean"),
        Integration=("Integration Score", "mean"),
        Support=("Customer Support Score", "mean"),
        AI=("AI Capability Score", "mean"),
        Security=("Security Score", "mean")
    )
    .reset_index()
)

benchmark["Benchmark Score"] = benchmark[
    [
        "UX",
        "Performance",
        "Integration",
        "Support",
        "AI",
        "Security"
    ]
].mean(axis=1)

fig = px.bar(
    benchmark,
    x="Product Name",
    y="Benchmark Score",
    text="Benchmark Score",
    title="Overall Product Benchmark Score"
)

fig.update_traces(
    texttemplate="%{text:.1f}",
    textposition="outside"
)

fig.update_layout(
    height=420,
    yaxis_title="Score",
    xaxis_title=""
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# ---------------------------------------------------------
# FEATURE COVERAGE + PRICING
# ---------------------------------------------------------

col1, col2 = st.columns(2)

with col1:

    st.markdown("### 📌 Feature Coverage")

    feature_count = (
        filtered_df
        .groupby("Product Name")["Feature Name"]
        .nunique()
        .reset_index()
    )

    feature_count.columns = [
        "Product",
        "Features"
    ]

    fig = px.bar(
        feature_count,
        x="Product",
        y="Features",
        text="Features",
        title="Feature Coverage by Product"
    )

    fig.update_layout(
        height=400,
        xaxis_title="",
        yaxis_title="Number of Features"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

with col2:

    st.markdown("### 💰 Pricing Benchmark")

    price_data = []

    for product in filtered_df["Product Name"].unique():

        if product == "Our Product":

            price = 29

        else:

            product_rows = filtered_df[
                filtered_df["Product Name"] == product
            ]

            price = product_rows[
                "Competitor Price"
            ].iloc[0]

        price_data.append({
            "Product": product,
            "Monthly Price": price
        })

    price_df = pd.DataFrame(price_data)

    fig = px.bar(
        price_df,
        x="Product",
        y="Monthly Price",
        text="Monthly Price",
        title="Monthly Subscription Price"
    )

    fig.update_layout(
        height=400,
        xaxis_title="",
        yaxis_title="Price ($)"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# ---------------------------------------------------------
# RADAR CHART
# ---------------------------------------------------------

st.markdown(
    '<div class="section-title">📡 Product Capability Analysis</div>',
    unsafe_allow_html=True
)

radar_metrics = [
    "User Experience Score",
    "Performance Score",
    "Integration Score",
    "Customer Support Score",
    "AI Capability Score",
    "Security Score"
]

radar = (
    filtered_df
    .groupby("Product Name")[radar_metrics]
    .mean()
    .reset_index()
)

fig = go.Figure()

for _, row in radar.iterrows():

    values = [
        row[column]
        for column in radar_metrics
    ]

    values.append(values[0])

    labels = radar_metrics + [
        radar_metrics[0]
    ]

    fig.add_trace(
        go.Scatterpolar(
            r=values,
            theta=labels,
            fill="toself",
            name=row["Product Name"]
        )
    )

fig.update_layout(
    polar=dict(
        radialaxis=dict(
            visible=True,
            range=[0, 100]
        )
    ),
    height=600
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# ---------------------------------------------------------
# CUSTOMER EXPERIENCE
# ---------------------------------------------------------

st.markdown(
    '<div class="section-title">⭐ Customer Experience</div>',
    unsafe_allow_html=True
)

customer_exp = (
    filtered_df
    .groupby("Product Name")
    .agg(
        Rating=("Customer Rating", "mean"),
        UX=("User Experience Score", "mean"),
        Support=("Customer Support Score", "mean")
    )
    .reset_index()
)

fig = px.bar(
    customer_exp,
    x="Product Name",
    y="Rating",
    text="Rating",
    title="Customer Rating Comparison"
)

fig.update_traces(
    texttemplate="%{text:.2f}",
    textposition="outside"
)

fig.update_layout(
    height=400,
    yaxis_title="Rating / 5",
    xaxis_title=""
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# ---------------------------------------------------------
# GAP ANALYSIS
# ---------------------------------------------------------

st.markdown(
    '<div class="section-title">🚨 Product Gap Analysis</div>',
    unsafe_allow_html=True
)

gap_table = (
    our_df[
        [
            "Feature Name",
            "Feature Category",
            "Customer Demand Score",
            "Feature Gap Score",
            "Opportunity Score",
            "Priority Level",
            "Recommended Action"
        ]
    ]
    .sort_values(
        "Opportunity Score",
        ascending=False
    )
    .head(10)
)

st.dataframe(
    gap_table,
    use_container_width=True,
    hide_index=True
)

# ---------------------------------------------------------
# OPPORTUNITY MATRIX
# ---------------------------------------------------------

st.markdown(
    '<div class="section-title">🎯 Opportunity Matrix</div>',
    unsafe_allow_html=True
)

fig = px.scatter(
    our_df,
    x="Customer Demand Score",
    y="Opportunity Score",
    size="Feature Importance Score",
    color="Priority Level",
    hover_name="Feature Name",
    title="Customer Demand vs Business Opportunity"
)

fig.update_layout(
    height=500
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# ---------------------------------------------------------
# POSITIONING MAP
# ---------------------------------------------------------

st.markdown(
    '<div class="section-title">🗺️ Competitive Positioning</div>',
    unsafe_allow_html=True
)

positioning = (
    filtered_df
    .groupby("Product Name")
    .agg(
        Feature_Richness=("Performance Score", "mean"),
        UX=("User Experience Score", "mean"),
        Price=("Competitor Price", "mean")
    )
    .reset_index()
)

positioning.loc[
    positioning["Product Name"] == "Our Product",
    "Price"
] = 29

fig = px.scatter(
    positioning,
    x="Price",
    y="Feature_Richness",
    size="UX",
    text="Product Name",
    title="Price vs Feature Richness"
)

fig.update_traces(
    textposition="top center"
)

fig.update_layout(
    height=500,
    xaxis_title="Monthly Price ($)",
    yaxis_title="Feature Richness"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# ---------------------------------------------------------
# ROADMAP
# ---------------------------------------------------------

st.markdown(
    '<div class="section-title">🗺️ Product Roadmap</div>',
    unsafe_allow_html=True
)

roadmap = (
    our_df
    .sort_values(
        "Opportunity Score",
        ascending=False
    )
)

now_items = roadmap[
    roadmap["Priority Level"] == "High"
].head(4)

next_items = roadmap[
    roadmap["Priority Level"] == "Medium"
].head(4)

later_items = roadmap[
    roadmap["Priority Level"].isin(
        ["Low", "Monitor"]
    )
].head(4)

r1, r2, r3 = st.columns(3)

with r1:

    st.markdown("### 🔴 NOW")

    if len(now_items) == 0:
        st.info("No high-priority items.")

    for feature in now_items["Feature Name"]:
        st.write(f"**• {feature}**")

with r2:

    st.markdown("### 🟡 NEXT")

    if len(next_items) == 0:
        st.info("No medium-priority items.")

    for feature in next_items["Feature Name"]:
        st.write(f"**• {feature}**")

with r3:

    st.markdown("### 🟢 LATER")

    if len(later_items) == 0:
        st.info("No later-stage items.")

    for feature in later_items["Feature Name"]:
        st.write(f"**• {feature}**")

# ---------------------------------------------------------
# RECOMMENDATIONS
# ---------------------------------------------------------

st.markdown(
    '<div class="section-title">💡 Recommended Product Actions</div>',
    unsafe_allow_html=True
)

recommendations = (
    our_df[
        [
            "Feature Name",
            "Priority Level",
            "Customer Demand Score",
            "Opportunity Score",
            "Recommended Action"
        ]
    ]
    .sort_values(
        "Opportunity Score",
        ascending=False
    )
    .head(10)
)

st.dataframe(
    recommendations,
    use_container_width=True,
    hide_index=True
)

# ---------------------------------------------------------
# FOOTER
# ---------------------------------------------------------

st.divider()

st.caption(
    "Competitive Product Benchmarking & Gap Analysis Tool | "
    "Product Management Portfolio Project | Synthetic Demo Dataset"
)